import boto3
import docker
import base64
import subprocess
from botocore.exceptions import NoCredentialsError, ClientError

class ECRImageTransfer:
    def __init__(self):
        self.docker_client = docker.from_env()

    def get_region_from_uri(self, ecr_uri):
        """Extract the AWS region from an ECR URI."""
        if "public.ecr.aws" in ecr_uri:
            return None  # No specific region for public ECR
        return ecr_uri.split('.')[3]

    def authenticate_ecr(self, ecr_url, region):
        """Authenticate to ECR using Docker CLI for a specific ECR URL and region."""
        if "public.ecr.aws" in ecr_url:
            print(f"No authentication required for public ECR at {ecr_url}")
            return
        
        ecr_client = boto3.client('ecr', region_name=region)
        try:
            auth_data = ecr_client.get_authorization_token()
            token = auth_data['authorizationData'][0]['authorizationToken']
            
            # Decode the token
            username, password = base64.b64decode(token).decode('utf-8').split(':')
            
            # Use Docker CLI to log in
            login_command = f"docker login -u {username} --password-stdin {ecr_url}"
            process = subprocess.Popen(login_command, stdin=subprocess.PIPE, shell=True)
            process.communicate(input=password.encode('utf-8'))
            
            if process.returncode == 0:
                print(f"Successfully authenticated to ECR at {ecr_url}")
            else:
                print("Docker login failed.")
        except (NoCredentialsError, ClientError) as e:
            print("Error authenticating to ECR:", str(e))
            raise

    def pull_image(self, image_name):
        """Pull an image from Docker Hub or ECR."""
        try:
            image = self.docker_client.images.pull(image_name)
            print(f"Successfully pulled image {image_name}")
            return image
        except docker.errors.ImageNotFound:
            print(f"Image {image_name} not found.")
        except docker.errors.APIError as e:
            print(f"Error pulling image {image_name}: {str(e)}")

    def tag_and_push_image(self, image, target_image_name):
        """Tag and push the image to the target ECR repository."""
        try:
            image.tag(target_image_name)
            print(f"Image tagged as {target_image_name}")
            
            for line in self.docker_client.images.push(target_image_name, stream=True, decode=True):
                print(line)
            print(f"Successfully pushed image to {target_image_name}")
        except docker.errors.APIError as e:
            print(f"Error tagging or pushing image: {str(e)}")

    def transfer_image(self, source_image_name, target_image_name):
        """Pull an image, tag it for the target ECR, and push it to the target ECR."""
        print("Starting image transfer...")

        # Determine if source is from Docker Hub, Public ECR, or Private ECR
        if "amazonaws.com" in source_image_name:
            if "public.ecr.aws" not in source_image_name:  # Only authenticate for private ECR
                # Extract source ECR URL and region, and authenticate
                source_ecr_url = source_image_name.split('/')[0]
                source_region = self.get_region_from_uri(source_image_name)
                self.authenticate_ecr(source_ecr_url, source_region)
        
        # Extract target ECR URL and region, and authenticate
        target_ecr_url = target_image_name.split('/')[0]
        target_region = self.get_region_from_uri(target_image_name)
        self.authenticate_ecr(target_ecr_url, target_region)
        
        # Pull the image from the source (Docker Hub or ECR)
        image = self.pull_image(source_image_name)
        if not image:
            print("Image pull failed.")
            return

        # Tag and push the image to the target ECR repository
        self.tag_and_push_image(image, target_image_name)


# Prompt user for input
source_image_name = input("Enter the source image (e.g., 'apache/airflow:3.1.1' for Docker Hub, 'public.ecr.aws/docker/library/nginx:latest' for public ECR, or '<account_id>.dkr.ecr.<region>.amazonaws.com/apache/spark-py:v3.3.2' for private ECR): ")
target_image_name = input("Enter the target ECR image URI (e.g., '<account_id>.dkr.ecr.<region>.amazonaws.com/apache/spark-py:v3.3.2'): ")

# Create an instance of the ECRImageTransfer class
transfer = ECRImageTransfer()

# Transfer the image
transfer.transfer_image(source_image_name, target_image_name)

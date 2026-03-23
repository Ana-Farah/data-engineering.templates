# Data Engineering - Templates

## Introduction
This repo provides template scripts to resolve useful tasks from Data Platform team.

### Terraform
- Build AWS resources using Terraform

### Python
- Generate diagrams as a code
- Manage S3 objects storage classes
- Migrate Harbor images to ECR

## Requirements

### Terraform
1. [Install Terraform](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/install-cli)

### Python modules
- Use requirements.txt to install all dependencies:

  ```
  python3 -m pip install -r requirements.txt
  ```

## Setup
1. Set environment variables
  - Set these two variables into your environment (generated automatically by AWS):

    ```
    export AWS_ACCESS_KEY_ID="<aws_access_key>"
    export AWS_SECRET_ACCESS_KEY="<aws_secret_key>"
    ```

  - Use os module to retrieve credentials:
    
    ```
    import os
    import boto3

    aws_key = os.getenv('AWS_ACCESS_KEY_ID')
    aws_secret = os.getnev('AWS_SECRET_ACCESS_KEY')

    def create_ec2(aws_key):
        client = boto3.client('ec2', aws_access_key_id = aws_key, aws_secret_access_key = aws_secret)
    ```
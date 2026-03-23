import boto3, json
from conf.logging_config import logger

class SecretsManager():
    
    def __init__(self, secret_name, region_name):
        self.secret_name = secret_name
        self.region_name = region_name

    def get_secret(self, text=False):
        
        client = boto3.client('secretsmanager', region_name=self.region_name)
        
        logger.info(f"Getting credentials '{self.secret_name}' from Secrets Manager..")
        response = client.get_secret_value(
            SecretId=self.secret_name
        )

        if text: 
            return response.get('SecretString')

        return json.loads(response.get('SecretString'))

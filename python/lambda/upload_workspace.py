import base64
import boto3
import json
import os
import requests
import ssl

from urllib import request, parse

DAG_ID = 'upload_to_workspace'
AIRFLOW_HOST = 'https://airflow.de.in.devneon.com.br'
host = f'{AIRFLOW_HOST}/api/v1/dags/{DAG_ID}/dagRuns'

s3 = boto3.client('s3')

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = parse.unquote_plus(event['Records'][0]['s3']['object']['key'], encoding='utf-8')
    try:
        response = s3.get_object(Bucket=bucket, Key=key)
        print(key + '   ' + response['ContentType'])
        
        if 'application/x-directory' not in response['ContentType'] :
            try:
                ssl._create_unverified_context
            except AttributeError:
                pass
            else:
                ssl._create_default_https_context = ssl._create_unverified_context
            
            params_airflow = {
                'conf': {
                    'path': key
                }
            }
            
            data = json.dumps(params_airflow)
            print(data)
            
            headers = {
                "Accept": "application/json",
                "Content-Type": "application/json"
            }
            
            user = base64.b64decode(os.environ['SVC_USERNAME']).decode('utf-8')
            password = base64.b64decode(os.environ['SVC_PASSWORD']).decode('utf-8')
            
            req = requests.post(
                host,
                headers=headers,
                data=data,
                auth=(user,password)
            )
            
            print(req.content)
            
        return True
    except Exception as e:
        print(e)
        print(f'Error getting object {key} from bucket {bucket}.')
        raise e

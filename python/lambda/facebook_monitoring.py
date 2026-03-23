# Lambda function to monitor and update Facebook API tokens
import requests, boto3, json
from datetime import date
from slack_sdk import WebClient

# Get the secret from AWS Secrets Manager
def get_fb_secret(secret_fb_name: str):
    client = boto3.client('secretsmanager', region_name='sa-east-1')
    fb_json = client.get_secret_value(SecretId=secret_fb_name)
    token = fb_json.get('SecretString')
    if token is None:
        raise ValueError('Secret not found')
    else:
        token = json.loads(token)
        return token

# Check the token status
def get_status_token(fb_token: str):
    url = 'https://graph.facebook.com/debug_token'
    hed = {'Authorization': 'Bearer {}'.format(fb_token)}
    response = requests.get('{}?input_token={}'.format(url, fb_token), headers=hed)
    if response.status_code == 200:
        return response.json()
    else:
        return None

def update_secret(application_name: str, token: dict, secret_fb_name: str):
    print(f'Updating Facebook API token from {application_name} application.')
    url = 'https://graph.facebook.com/v17.0/oauth/access_token'
    params = {
        'grant_type': 'fb_exchange_token',
        'client_id': token.get('fb_id'),
        'client_secret': token.get('fb_secret'),
        'fb_exchange_token': token.get('fb_token')
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        new_token = response.json().get('access_token')
        if new_token is not None:
            token['fb_token'] = new_token
            client = boto3.client('secretsmanager', region_name='sa-east-1')
            client.put_secret_value(SecretId=secret_fb_name, SecretString=json.dumps(token))
            print(f'Secret {secret_fb_name} updated successfully.')
        else:
            print('Error: New token not received.')
    else:
        print(f'Error: {response.status_code} - {response.text}')

def get_slack_token(secret_slack_name: str):
    client = boto3.client('secretsmanager', region_name='sa-east-1')
    slack_json = client.get_secret_value(SecretId=secret_slack_name).get('SecretString')
    slack_token = json.loads(slack_json).get('bot_user_oauth_access_token')
    return slack_token

def delta_days(delta, application_name: str, airflow_dag: str, secret_fb_name: str):
    secret_slack_name = 'prod/engenhariadedados/jarvis'
    slack_token = get_slack_token(secret_slack_name)
    client = WebClient(token=slack_token)
    airflow_dag_name = airflow_dag[airflow_dag.rfind('/') + 1:]
    message = f'Facebook API token from {application_name} application will expire in {delta.days} days.\nAffected dag: <{airflow_dag}|{airflow_dag_name}>\nSecret Name: {secret_fb_name}\n'
    client.chat_postMessage(
        channel='dataplatform-servicenow-requests', #time_marketing_analytics
        text=message
        )

def lambda_handler(event, context):
    secret_list = ['prod/engenhariadedados/google_facebook_mei', 'prod/engenhariadedados/google_facebook_pf']
    for secret in secret_list:
        secret_fb_name = secret
        token = get_fb_secret(secret_fb_name)
        fb_token = token.get('fb_token')
        result_json = get_status_token(fb_token)
        if result_json is not None:
            expiration_date = result_json['data'].get('expires_at')
            expire_date = date.fromtimestamp(expiration_date)
            current_date = date.today()
            delta = expire_date - current_date
            application_name = result_json['data'].get('application')
            airflow_dag = token.get('fb_airflow_dag')
            if delta.days > 0:
                delta_days(delta, application_name, airflow_dag, secret_fb_name)
            else:
                update_secret(application_name, token, secret_fb_name)
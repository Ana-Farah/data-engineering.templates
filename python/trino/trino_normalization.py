import boto3, yaml, time
from getpass import getpass

# se ocorrer erro mudar a região default da aws para us-west-2 (local onde a secret de prod fica)
# no arquivo .aws/credencials

def aws_credentials(profile_name: str, region_name: str):
    session = boto3.Session(profile_name=profile_name)
    client = session.client('secretsmanager', region_name=region_name)
    return client

def list_secrets(Filters: list):
    client = aws_credentials('svc_de', 'sa-east-1')
    response = client.list_secrets(Filters=Filters)
    secrets = response['SecretList']
    while 'NextToken' in response:
        response = client.list_secrets(Filters=Filters, NextToken=response['NextToken'])
        secrets.extend(response['SecretList'])
    return secrets
    
Filters=[
            {
                'Key': 'tag-key',
                'Values': ['database']
            },
            {
                'Key': 'tag-value',
                'Values': ['sql-server']
            }
        ]

# response = list_secrets(Filters)
# secret_list = [secret.get('Name') for secret in response]

with open('config/prd.yaml', 'r') as file:
    data = yaml.safe_load(file)

base_list = ['TRANSACTIONS', 'COURT_BLOCK_TRANSACTION', 'CUSTOMER_REGISTER', 'HUB_BENEFITS', 'CITRINE', 'CITRINE_CREDIT_CARD', 'COLLATERAL_CREDIT', 'CREDIT_CARD_ACCOUNT', 'CREDIT_CARD_LIMIT', 'CREDIT_OPERATION', 'CREDIT_OPERATION_ACCOUNTING', 'CREDIT_OPERATION_CADOC', 'CREDIT_OPERATION_RISK', 'FINANCIAL_COLLATERAL', 'FINANCIAL_COLLATERAL_CONTRACT', 'CDB', 'INVESTMENT', 'POSITION_KEEPING', 'PIX', 'OPBK_CONSENT_PAYMENT_INTEGRATION', 'OPBK_PIX_INTEGRATION']
trino_list = data.get('catalog').get('propertiesSecrets').split('\n')
user = 'svc_trino'
password = getpass()

def get_secret_value(secret_name: str):
    client = aws_credentials('svc_de', 'sa-east-1')
    response = client.get_secret_value(SecretId=secret_name)
    return response.get('SecretString')

for item in trino_list:
    if item.split(',')[0] in base_list:
        print('-'*50)
        print(f'Encontrado: {item.split(",")[0]}')
        print(f'Encontrado: {item.split(",")[1]}')
        secret_value = get_secret_value(item.split(',')[1])
        with open('secret.txt', 'w+') as file:
            file.write(secret_value)
        with open('secret.txt', 'r') as file:
            lines = file.readlines()    
        with open('secret.txt', 'w') as file:
            for line in lines:
                if line.startswith('connection-user'):
                    line = f'connection-user={user}\n'
                elif line.startswith('connection-password'):
                    line = f'connection-password={password}\n'
                file.write(line)
        client = aws_credentials('svc_de', 'sa-east-1')
        client.update_secret(SecretId=item.split(',')[1], SecretString=open('secret.txt', 'r').read())
        time.sleep(5)
        print('-'*50)
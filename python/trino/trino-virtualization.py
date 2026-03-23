import boto3, yaml

# List of Trino catalogs to be virtualized
trino_catalogs = [
    # {   # NÃO VIRTUALIZAR POR ENQUANTO - Regras de mascaramento não foram levantadas ainda
    #     'server': 'aws-rds-sql-card-security-prod.cijmmedlvewz.sa-east-1.rds.amazonaws.com',
    #     'catalogs': [
    #         'CARD_SECURITY'
    #     ]
    # },
    # {   # NÃO VIRTUALIZAR POR ENQUANTO - Não possui réplica de leitura
    #     'server': 'aws-rds-sql-customercontact-prod.cijmmedlvewz.sa-east-1.rds.amazonaws.com',
    #     'catalogs': [
    #         'CUSTOMER_CONTACT'
    #     ]
    # },
    # {   # NÃO VIRTUALIZAR POR ENQUANTO - Não possui réplica de leitura
    #     'server': 'aws-rds-sql-personaccess-prod.cijmmedlvewz.sa-east-1.rds.amazonaws.com',
    #     'catalogs': [
    #         'PERSON_ACCESS'
    #     ]
    # },
    # {   # NÃO VIRTUALIZAR POR ENQUANTO - Não possui réplica de leitura
    #     'server': 'aws-rds-sql-prty-auth-access-management-prod.cijmmedlvewz.sa-east-1.rds.amazonaws.com',
    #     'catalogs': [
    #         'PRTY_AUTH_ACCESS_MANAGEMENT'
    #     ]
    # },
    # {   # NÃO VIRTUALIZAR POR ENQUANTO - Não possui réplica de leitura
    #     'server': 'neonprdlimit.cijmmedlvewz.sa-east-1.rds.amazonaws.com',
    #     'catalogs': [
    #         'FRAUD_LIMIT'
    #     ]
    # },
    # {   # NÃO VIRTUALIZAR POR ENQUANTO - Regras de mascaramento não foram levantadas ainda
    #     'server': 'aws-rds-sql-consigamais-prod.cijmmedlvewz.sa-east-1.rds.amazonaws.com',
    #     'catalogs': [
    #         'access_profile',
    #         'assinatura_digital',
    #         'biorc_integracao',
    #         'chatbot_fgts',
    #         'consignado_log',
    #         'consignado-consiga',
    #         'elastic-job',
    #         'fgts_log',
    #         'PAYROLL_CCB_AUDIT',
    #         'portalrh',
    #         'propostasqitech_log',
    #         'servico_unico',
    #         'shopp-consiga',
    #         'SSISDB'
    #     ]
    # }
]

def aws_credentials(profile_name: str, region_name: str):
    session = boto3.Session(profile_name=profile_name)
    client = session.client('secretsmanager', region_name=region_name)
    return client

def create_secret(client, catalog: str):
    response = client.create_secret(
        Name = f'prod/engenhariadedados/trino/catalog/{catalog.lower().replace("-", "_")}',
        SecretString = open('secret.txt', 'r').read(),
        Tags = [
            {
                'Key': 'database',
                'Value': 'sql-server'
            }
        ]
    )
    print(response)

with open('config/prd.yaml', 'r') as file:
    data = yaml.safe_load(file)

trino_list = data.get('catalog').get('propertiesSecrets').split('\n')
secret_list = [secret.split(',')[0] for secret in trino_list]

for item in trino_catalogs:
    for catalog in item.get('catalogs'):
        if catalog not in secret_list:
            server_name = item.get('server')
            with open('secret.txt', 'r') as file:
                lines = file.readlines()
            with open('secret.txt', 'w') as file:
                for line in lines:
                    if line.startswith('connection-url'):
                        line = f'connection-url=jdbc:sqlserver://{server_name}:1433;databaseName={catalog};encrypt=true;trustServerCertificate=true;queryTimeout=10\n'
                    file.write(line)
            # client = aws_credentials('svceng', 'sa-east-1')  # Descomentar para criar as secrets
            # create_secret(client, catalog)  # Descomentar para criar as secrets
            with open('config/prd.yaml', 'a') as file:
                file.write(f'\n    {catalog.upper().replace("-", "_")},prod/engenhariadedados/trino/catalog/{catalog.lower().replace("-", "_")}')

### Necessário validar como será virtualizado os catálogos abaixo:
# exception_list = [
#     'CREDIT_LIMIT_ANALYSIS', # conflito com base mongoDB
#     'ISSUED_DEVICE_TRACKING', # catálogo existente, padronizar svc_trino
#     'PRODUCT_OFFER_INTEGRATION', # conflito com base mongoDB
#     'CREDIT_ANALYSIS', # conflito com base mongoDB
#     'LOYALTY_ACCOUNT', # catálogo existente, padronizar svc_trino
#     'BILLING', # catálogo existente, padronizar svc_trino
#     'BILLING_INTEGRATION', # conflito com base mongoDB
#     'CARD', # catálogo existente, padronizar svc_trino
#     'CHECKING_ACCOUNT', # catálogo existente, padronizar svc_trino
#     'CUSTOMER_CONTACT_MANAGEMENT', # catálogo existente, padronizar svc_trino
#     'RISCODB', # catálogo existente, padronizar svc_trino
# ]
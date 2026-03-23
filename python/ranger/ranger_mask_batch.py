import requests, base64
from getpass import getpass
from datetime import datetime, timedelta

#fulfill
users = []
roles = ['grp-g-presto_users', 'grp-g-datalake_users_r']

user = input('User: ')
pwd = getpass('Password: ')
url = 'https://ranger-trino.de.in.devneon.com.br'

def get_credentials(user: str, pwd: str):
    credential = base64.b64encode(bytes(f'{user}:{pwd}', 'utf-8')).decode('utf-8')
    headers = {'accept': 'application/json', 'Authorization': f'Basic {credential}'}
    return headers

headers = get_credentials(user, pwd)

# Create list with the catalogs that will be masked, if not all
catalog_list = ['']

with open('trino_masks_new.txt', 'r') as file:
    for line in file:
        record = line.strip().split(';')

        catalog = record[1].lower()
        schema = record[2].lower()
        table = record[3].lower()
        column = record[4].lower()
        dataType = record[5].lower()
        to_mask = record[8].lower()

        if dataType in ('date', 'datetime', 'datetime2', 'datetimeoffset', 'time', 'timestamp'):
            dataMaskType = {
                'dataMaskType': 'CUSTOM', 
                'valueExpr': "date('9999-09-09')"
            }
        # elif dataType in ('bigint'):
        #     dataMaskType = {
        #         "dataMaskType": "CUSTOM",
        #         "valueExpr": "cast(99999999 as bigint)"
        #     }
        # elif dataType in ('decimal','money','numeric'):
        #     dataMaskType = {
        #         "dataMaskType": "CUSTOM",
        #         "valueExpr": "cast(99999999 as decimal(8,0))" # Arrumar tamanho e precisão
        #     }
        else:
            dataMaskType = {
                'dataMaskType': 'MASK_HASH' # MASK_NONE | MASK_HASH
            }

        if catalog in catalog_list and to_mask == 's':
            # for column in mask_columns:
            mask_policy = {
                'isEnabled': True, 
                'service': 'trino', 
                'name': f'{catalog}.{schema}.{table}.{column}',
                'policyType': 1, 
                'policyPriority': 1, 
                'description': f'Policy for {column} column, {table} table.', 
                'isAuditEnabled': True, 
                'resources': {
                    'schema': {
                        'values': [schema], 
                        'isExcludes': False, 
                        'isRecursive': False
                        }, 
                        'catalog': {
                            'values': [catalog], 
                            'isExcludes': False, 
                            'isRecursive': False
                        }, 
                        'column': {
                            'values': [column], 
                            'isExcludes': False, 
                            'isRecursive': False
                        }, 
                        'table': {
                            'values': [table], 
                            'isExcludes': False, 
                            'isRecursive': False
                        }
                    }, 
                    'policyItems': [], 
                    'denyPolicyItems': [], 
                    'allowExceptions': [], 
                    'denyExceptions': [], 
                    'dataMaskPolicyItems': [
                        {
                            'accesses': [
                                {
                                    'type': 'select', 'isAllowed': True
                                }
                            ], 
                            'users': users, 
                            'groups': [], 
                            'roles': roles, 
                            'conditions': [], 
                            'delegateAdmin': False, 
                            'dataMaskInfo': dataMaskType                     
                        }
                    ], 
                    'rowFilterPolicyItems': [], 
                    'serviceType': 'trino', 
                    'options': {}, 
                    'validitySchedules': [], 
                    'policyLabels': [], 
                    'zoneName': catalog, 
                    'isDenyAllElse': False
            }

            try:
                response = requests.post(f'{url}/service/plugins/policies', headers=headers, json=mask_policy)
                print(f"Status of requested code for mask policy {mask_policy.get('name')}: {response.status_code}")
            except Exception as e:
                print(f"Error for mask policy {mask_policy.get('name')}: {e}")

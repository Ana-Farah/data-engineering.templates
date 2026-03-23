import requests, base64
from getpass import getpass

# Function to authenticate in Ranger using basic authentication
def get_credentials(user: str, pwd: str):
    credential = base64.b64encode(bytes(f'{user}:{pwd}', 'utf-8')).decode('utf-8')
    headers = {'accept': 'application/json', 'Authorization': f'Basic {credential}'}
    return headers

# Function to create security zone and delete default policies
def create_zone(url: str, catalog_name: str):
    dict_zone = {
        'isEnabled': True, 
        'name': f'{catalog_name.lower()}', 
        'services': {
            'trino': {
                'resources': [
                    {
                        'schema': schema_list, 
                        'catalog': [f'{catalog_name.lower()}'], 
                        'column': ['*'], 
                        'table': ['*']
                    }
                ]
            }
        }, 
        'tagServices': [], 
        'adminUsers': owner_list, 
        'adminUserGroups': ['grp-g-apache_ranger_admin'], 
        'auditUsers': owner_list, 
        'auditUserGroups': ['grp-g-apache_ranger_admin'], 
        'description': ''
    }

    response = requests.post(f'{url}/service/zones/zones', headers=headers, json=dict_zone)
    print(f'Status of creation of security zone: {catalog_name.lower()}: {response.status_code}')
    r_policy = requests.get(f'{url}/service/plugins/policies?zoneName={catalog_name.lower()}', headers=headers)
    if r_policy.status_code == 200:
        for policy in r_policy.json()['policies']:
            policy_id = policy.get('id')
            response = requests.delete(f'{url}/service/plugins/policies/{policy_id}', headers=headers)
            print(f'Status of delete default policy id: {policy_id}: {response.status_code}')

def create_policies(url: str, catalog_name: str):
    default_policies = [
        {
            'isEnabled': True, 
            'service': 'trino',
            'zoneName': f'{catalog_name.lower()}',
            'name': 'Default - All tables permission', 
            'policyType': 0, 
            'policyPriority': 0,
            'version': 1, 
            'description': '', 
            'isAuditEnabled': True, 
            'resources': {
                'schema': {
                    'values': schema_list
                }, 
                'catalog': {
                    'values': [f'{catalog_name.lower()}']
                }, 
                'column': {
                    'values': ['*']
                }, 
                'table': {
                    'values': ['*']
                }
            }, 
                'policyItems': [
                    {'accesses': [
                        {'type': 'select', 'isAllowed': True}, 
                        {'type': 'use', 'isAllowed': True}, 
                        {'type': 'show', 'isAllowed': True}, 
                        {'type': 'execute', 'isAllowed': True}], 
                        'users': owner_list, 
                        'groups': [], 
                        'roles': ['admin-data-engineering'], 
                        'conditions': [],
                        'delegateAdmin': False}
                ]
        },
        {
            'isEnabled': True,
            'service': 'trino',
            'zoneName': f'{catalog_name.lower()}',
            'name': f'Default - Only view on {catalog_name.lower()} catalog', 
            'policyType': 0, 
            'policyPriority': 0, 
            'description': '', 
            'isAuditEnabled': True, 
            'resources': {
                'catalog': {
                    'values': [f'{catalog_name.lower()}']
                }
            }, 
            'policyItems': [
                {'accesses': [
                    {'type': 'select', 'isAllowed': True}, 
                    {'type': 'use', 'isAllowed': True}], 
                    'users': owner_list, 
                    'groups': [''], 
                    'roles': ['grp-g-presto_users', 'grp-g-datalake_users_r'],
                    'conditions': [],
                    'delegateAdmin': False
                }
            ]
        },
        {
            'isEnabled': True, 
            'service': 'trino',
            'zoneName': f'{catalog_name.lower()}', 
            'name': f'Default - Only view on {catalog_name.lower()} schema',
            'policyType': 0, 
            'policyPriority': 0,
            'description': '', 
            'isAuditEnabled': True, 
            'resources': {
                'schema': {
                    'values': schema_list
                }, 
                'catalog': {
                    'values': [f'{catalog_name.lower()}']
                },
            }, 
                'policyItems': [
                    {'accesses': [
                        {'type': 'select', 'isAllowed': True}, 
                        {'type': 'use', 'isAllowed': True}], 
                        'users': owner_list, 
                        'groups': [], 
                        'roles': ['grp-g-presto_users', 'grp-g-datalake_users_r'],
                        'conditions': [],
                        'delegateAdmin': False}
                ]
        },
        {
            'isEnabled': True, 
            'service': 'trino',
            'zoneName': f'{catalog_name.lower()}', 
            'name': f'Default - Only view on {catalog_name.lower()} tables',
            'policyType': 0, 
            'policyPriority': 0,
            'description': '', 
            'isAuditEnabled': True, 
            'resources': { 
                'schema': {
                    'values': schema_list
                }, 
                'catalog': {
                    'values': [f'{catalog_name.lower()}']
                },
                'table': {
                    'values': ['*']
                }
            },  
                'policyItems': [
                    {'accesses': [
                        {'type': 'select', 'isAllowed': True}
                        ], 
                        'users': owner_list, 
                        'groups': [''], 
                        'roles': ['grp-g-presto_users', 'grp-g-datalake_users_r'],
                        'conditions': [],
                        'delegateAdmin': False}
                ]
        }
    ]

    for policy in default_policies:
        response = requests.post(f'{url}/service/plugins/policies', headers=headers, json=policy)
        print(f'Status of creation policy for catalog: {catalog_name.lower()}: {response.status_code}')

# Include the security zone names
catalog_list = ['<catalog_name>']  # catalogs to be created
owner_list = ['<users>']  # all users to be owner of the security zone
schema_list = ['*']  # * for all schemas or change it to add more catalogs
user = input('User: ')
pwd = getpass('Password: ')
url = 'https://ranger-trino.de.in.devneon.com.br'
headers = get_credentials(user, pwd)

for catalog_name in catalog_list:
    create_zone(url, catalog_name)
    create_policies(url, catalog_name)

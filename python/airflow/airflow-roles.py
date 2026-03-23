import requests
from getpass import getpass

def update_role(url: str, role_name: str, input_list: list):
    #validate if role exists
    try:
        response = requests.get('{}/api/v1/roles/{}'.format(url, role_name))
        if response.status_code == 200:
            print('-'*10 + 'Role {} already exists!'.format(role_name) + '-'*10)
            role_dict = create_airflow_permissions(input_list, role_name)
            response = requests.patch('{}/api/v1/roles/{}'.format(url, role_name), json=role_dict, auth=(user, pwd))
        else:
            print('Status: {}'.format(response.status_code))
    except Exception as e:
        print(e)

def create_airflow_permissions(input_list: list, role_name: str):
    # Fix: Provide a key-value pair in the dictionary creation
    dict_base = {'actions': [], 'name': role_name}
    for action, resource in input_list:
        dict_base['actions'].append({'action': {'name': 'can_{}'.format(action)}, 'resource': {'name': 'DAG:{}'.format(resource)}})
    return dict_base

url = 'https://airflow.de.in.devneon.com.br'
role_name = 'EmprestimoMEI'
user = 'u001274'
pwd = getpass()

input_list = [
    ('create','transformation__emprestimomei_processo_dashboard_crm_ep')
    ]
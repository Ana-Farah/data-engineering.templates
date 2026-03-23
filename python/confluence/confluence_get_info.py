import requests
from getpass import getpass

url = 'https://neonpagamentos.atlassian.net/'
spaces = 'wiki/api/v2/spaces' # if you want to get a specific space, use 'wiki/api/v2/spaces?keys=SPACEKEY'
user = 'email'
pwd = getpass('Password: ')
headers = {
        'Accept': 'application/json'
    }

def get_space(url, spaces, **kwargs):
    print('-' * 10)
    r = requests.get(url + spaces, headers=headers, auth=(user, pwd))
    print(r.json().get('_links'))
    if r.status_code == 200 and r.json().get('_links') != {}:
        next_link = r.json().get('_links').get('next')
        get_space(url, spaces=next_link, headers=headers, auth=(user, pwd))
    else:
        print('Erro ao acessar a API ou a consulta encerrou!')

all_spaces = get_space(url, spaces, user=user, pwd=pwd, headers=headers)
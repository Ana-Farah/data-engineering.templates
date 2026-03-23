import requests
import json

from getpass import getpass

# URL base do Apache Ranger
RANGER_URL = "https://ranger-trino.de.in.devneon.com.br"

# Nome do serviço Trino no Apache Ranger
service_name = "trino"  # Substitua pelo nome do seu serviço Trino

# Substitua por suas credenciais de autenticação
print('Entre com seu usuário e senha do Ranger')
username = input('Usuário: ')
password = getpass('Senha: ')

auth = (username, password)

# Criando a URL para a solicitação GET
url = f"{RANGER_URL}/service/public/v2/api/policy?servicename={service_name}"
url_create_policy = f"{RANGER_URL}/service/public/v2/api/policy"

# Parâmetros para paginação e tipo de política
# policyType: 0 - access, 1 - data-mask, 2 - row-filter
params = {
    "startIndex": 0,
    "pageSize": 500,
    "policyType": 1,
    "zoneName": "trusted_databasecore"  # Para recuperar policies de alguma SZ específica, descomente essa linha e altere o valor
}

while True:
    # Enviando a solicitação GET
    response = requests.get(url, auth=auth, params=params)

    if response.status_code == 200:
        all_policies = response.json()

        masking_policies = [policy for policy in all_policies
                            if 'trusted_zone.trusted_databasecore.' in policy.get('name', '').lower()]  # Alterar pelo prefixo das policies que desejar copiar

        # Imprimimdo o nome das políticas filtradas
        for policy in masking_policies:
            
            # Recuperando as propriedades/definições da política por id
            url_id = f"{url_create_policy}/{policy['id']}?servicename={service_name}"
            source_policy = requests.get(url_id, auth=auth)
            
            source_policy = source_policy.json()

            # Criar nome para a nova política
            policy_name = policy['name'].split('.')

            ## Será necessário escolher uma das formas abaixo para definir os valores de catalog, schema, table e column ##
            # De SZ para SZ. Descomentar abaixo.
            # catalog = 'trusted_zone'
            # schema = 'trusted_' + policy_name[0].lower()
            # table = policy_name[1].lower() + '_' + policy_name[2].lower()
            # column = policy_name[3].lower()

            # De Global para SZ. Descomentar abaixo.
            # catalog = policy_name[1].lower()
            # schema, table = policy_name[2].lower().split('_', 1)
            # column = policy_name[3].lower()

            # De Global para SZ. Alterando valores. Descomentar abaixo.
            # catalog = policy_name[1].lower().split('_',1)[-1]
            # schema = 'dbo'
            # table = policy_name[2].lower()
            # column = policy_name[3].lower()

            # De SZ para Global. Sem alterar valores do nome da policy. Descomentar abaixo.
            # catalog = policy_name[0].lower()
            # schema = policy_name[1].lower()
            # table = policy_name[2].lower()
            # column = policy_name[3].lower()
            # service_now = policy_name[4] if len(policy_name) == 5 else None

            if service_now:
                target_policy_name = f"{catalog}.{schema}.{table}.{column}.{service_now}"
            else:
                target_policy_name = f"{catalog}.{schema}.{table}.{column}"

            # Caso precisar adicionar uma nova condição de desmascaramento, descomentar a variável "unmask_condition" e alterar os seguintes valores:
            # - type: Permissões no campo
            # - users: Usuários que vão ter permissão (separado por vírgula)
            # - roles: Roles que vão ter permissão (separado por vírgula)
            # unmask_condition = {"accesses": [{"type": "select", "isAllowed": True}], "users": [], "groups": [], "roles": [], "conditions": [], "delegateAdmin": False, "dataMaskInfo": {"dataMaskType": "MASK_NONE", "valueExpr": ""}}

            # Atualizando os campos que serão utilizados na criação da política
            target_policy = source_policy
            target_policy['name'] = target_policy_name
            # target_policy['description'] = ''  # Adicionar alguma descrição (opcional)
            target_policy['resources']['catalog']['values'] = [catalog]
            target_policy['resources']['schema']['values'] = [schema]
            target_policy['resources']['table']['values'] = [table]
            target_policy['resources']['column']['values'] = [column]
            # target_policy['dataMaskPolicyItems'].insert(0,unmask_condition)  # Se descomentar a variável unmask_condition, descomentar essa linha
            target_policy['zoneName'] = ''  # Em alguns casos utilizar a variável schema
            target_policy.pop('id')

            # Criando novas políticas copiando de um lugar para outro
            headers = {
                'Content-Type': 'application/json'
            }

            response = requests.post(url_create_policy, auth=auth, headers=headers, data=json.dumps(target_policy))

            print(f"Source: {policy['name']} ({policy['id']}) - Target: {target_policy_name}")

        # Parar o loop caso não tenham mais políticas disponíveis
        if len(all_policies) < params['pageSize']:
            break
        
        # Incrementando o startIndex para a próxima requisição
        params['startIndex'] += params['pageSize']

    else:
        print(f"Erro ao buscar políticas: {response.status_code} - {response.text}")

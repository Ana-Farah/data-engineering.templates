import boto3, ldap, json
from getpass import getpass

def try_ldap_bind(ldap_host, base_dn, admin_user, admin_pass, email_user):
    try:
        ldap_conn = ldap.initialize(ldap_host)
    except ldap.SERVER_DOWN:
        print("Can't contact LDAP server")
        exit(4)
    try:
        admin_user = admin_user[:admin_user.find(',')]
        admin_user = admin_user.lstrip('CN=')
        ldap_conn.simple_bind_s(admin_user, admin_pass)
        user_dn = ldap_search(ldap_conn, base_dn, email_user)
        print('Seguem as informações sobre o usuário: \n {}'.format(user_dn))
    except (ldap.INVALID_CREDENTIALS):
        print("This password is incorrect!")

def ldap_search(ldap_conn, base_dn, email_user):
    base_dn = base_dn
    search_scope = ldap.SCOPE_SUBTREE
    search_filter = 'userPrincipalName={}'.format(email_user)
    retrieve_attributes = ['distinguishedName', 'sAMAccountName']
    r_search = ldap_conn.search(base_dn, search_scope, search_filter, retrieve_attributes)
    result_status, result_data = ldap_conn.result(r_search, 0)
    return result_data[0][1]

def use_aws_profile(profile_name):
    session = boto3.Session(profile_name = profile_name)
    client = session.client('secretsmanager', region_name='sa-east-1')
    return client

def use_aws_keys(aws_access_key_id, aws_secret_access_key, region_name):
    client = boto3.client(
        'secretsmanager',
        aws_access_key_id = aws_access_key_id,
        aws_secret_access_key = aws_secret_access_key,
        region_name = region_name
    )
    return client

def choose_option():
    choice_value = input('Digite a opção para autenticação: \n 1-AWS profile\n 2-AWS key/secret\n')
    if choice_value == '1':
        profile_name = input('Digite o perfil: ')
        boto_client = use_aws_profile(profile_name)
    elif choice_value == '2':
        aws_access_key_id = getpass('Digite a AWS key: ')
        aws_secret_access_key = getpass('Digite a AWS secret: ')
        region_name = input('Digite a região (exemplo: sa-east-1): ')
        boto_client = use_aws_keys(aws_access_key_id, aws_secret_access_key, region_name)
    else:
        print('Escolha inválida!\n')
        choose_option()
    return boto_client

def get_secret_value(boto_client):
    response = boto_client.get_secret_value(SecretId = 'prod/engenhariadedados/apache_ranger')
    secret_dict = json.loads(response.get('SecretString'))
    return secret_dict

boto_client = choose_option()
credentials_config = get_secret_value(boto_client)
ldap_host = credentials_config.get('SYNC_LDAP_URL')
base_dn = credentials_config.get('SYNC_LDAP_USER_SEARCH_BASE')
admin_user = credentials_config.get('SYNC_LDAP_BIND_DN')
admin_pass = credentials_config.get('SYNC_LDAP_BIND_PASSWORD')
email_user = input('Digite o email do usuário Neon: ')
try_ldap_bind(ldap_host, base_dn, admin_user, admin_pass, email_user)
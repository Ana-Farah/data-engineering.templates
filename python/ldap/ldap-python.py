import ldap, sys, logging

add_member = sys.argv[1]
get_user = sys.argv[2]
user_name = r'neon\{}'.format(get_user)
admin_pass = sys.argv[3]

def try_ldap_bind(ldap_host, user_name, admin_pass):
    try:
        ldap_conn = ldap.initialize(ldap_host)
    except ldap.SERVER_DOWN:
        print("Can't contact LDAP server")
        exit(4)
    try:
        ldap_conn.simple_bind_s(user_name, admin_pass)
    except (ldap.INVALID_CREDENTIALS):
        print("This password is incorrect!")
    user_info = ldap_search(ldap_conn)
    user_dn = user_info[0][1].get('distinguishedName')
    add_datahub_group(ldap_conn, user_dn)
    add_datalake_group(ldap_conn, user_dn)

def add_datahub_group(ldap_conn, user_dn):
    group_dn = 'cn=GRP-G-DataHub_readers,OU=Global,OU=Groups,OU=Sites,DC=neon,DC=local'
    try:
        ldap_conn.modify_s(
            group_dn, 
            [(ldap.MOD_ADD, 'member', user_dn),]
            )
    except ldap.ALREADY_EXISTS:
        print(f'{user_dn} is already a member of {group_dn}')
    
def add_datalake_group(ldap_conn, user_dn):
    group_dn = 'cn=GRP-G-Datalake_Users_R,OU=Global,OU=Groups,OU=Sites,DC=neon,DC=local'
    try:
        ldap_conn.modify_s(
            group_dn, 
            [(ldap.MOD_ADD, 'member', user_dn),]
            )
    except ldap.ALREADY_EXISTS:
        print(f'{user_dn} is already a member of {group_dn}')

def ldap_search(ldap_conn):
    base_dn = 'ou=Sites,dc=neon,dc=local'
    search_scope = ldap.SCOPE_SUBTREE
    search_filter = f'sAMAccountName={add_member}'
    retrieve_attributes = ['distinguishedName']
    r_search = ldap_conn.search(base_dn, search_scope, search_filter, retrieve_attributes)
    result_status, result_data = ldap_conn.result(r_search, 0)
    return result_data

ldap_host = 'ldap://neon.local'
try_ldap_bind(ldap_host, user_name, admin_pass)

import ldap, sys, credential, qs_manager

# Variables
add_member = sys.argv[1]
aws_access_key = sys.argv[2]
aws_secret_access = sys.argv[3]
qs_profile = sys.argv[4]
environment = 'hml'
credentials = credential.get_secret(aws_access_key = aws_access_key, 
                                    aws_secret_access = aws_secret_access, 
                                    environment = environment)
admin_user = r'{}'.format(credentials.get('admin_user'))
admin_pass = credentials.get('admin_pass')
ldap_host = credentials.get('ldap_url')
base_dn = credentials.get('ldap_base_dn')
group_name = credentials.get('group_name')

def try_ldap_bind(ldap_host, base_dn, group_name, admin_user, admin_pass):
    try:
        ldap_conn = ldap.initialize(ldap_host)
    except ldap.SERVER_DOWN:
        print("Can't contact LDAP server")
        exit(4)
    try:
        ldap_conn.simple_bind_s(admin_user, admin_pass)
        result_data = ldap_search(ldap_conn, base_dn)
        user_dn = result_data.get('distinguishedName')
        user_name = result_data.get('userPrincipalName')[0].decode()
        if qs_profile.lower() == 'author':
            qs_manager.user_search(user_name, aws_access_key, aws_secret_access)
        else:
            print('Argument not valid!')
        group_dn = group_name
        ldap_conn.modify_s(
            group_dn,
            [
                (ldap.MOD_ADD, 'member', user_dn),
            ])
    except (ldap.INVALID_CREDENTIALS):
        print("This password is incorrect!")

def ldap_search(ldap_conn, base_dn):
    base_dn = base_dn
    search_scope = ldap.SCOPE_SUBTREE
    search_filter = 'sAMAccountName={}'.format(add_member)
    retrieve_attributes = ['distinguishedName', 'userPrincipalName']
    r_search = ldap_conn.search(base_dn, search_scope, search_filter, retrieve_attributes)
    _, result_data = ldap_conn.result(r_search, 0)
    return result_data[0][1]

try_ldap_bind(ldap_host, base_dn, group_name, admin_user, admin_pass)
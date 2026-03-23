import base64, json

from apache_ranger.client.ranger_client import RangerClient
from apache_ranger.model.ranger_security_zone import \
    RangerSecurityZone, RangerSecurityZoneService
from apache_ranger.model.ranger_policy import RangerPolicy, RangerPolicyResource, \
    RangerPolicyItemAccess, RangerPolicyItem

from utils.http_request import HttpRequest
from conf.constants import RANGER_SECRET_NAME, REGION
from secrets_manager import SecretsManager
from conf.logging_config import logger


class RangerConnection():
    def connect(self) -> RangerClient:
        credentials = SecretsManager(
                secret_name=RANGER_SECRET_NAME, 
                region_name=REGION
            ).get_secret()
        
        ranger_auth = (credentials['username'], credentials['password'])
        return RangerClient(url=credentials['host'], auth=ranger_auth)
    

class Credentials():
    def get(self) -> dict:
        credentials = SecretsManager(
                secret_name=RANGER_SECRET_NAME, 
                region_name=REGION
            ).get_secret()
        
        return credentials


class Authentication():
    def get_credentials(self) -> dict:
        return Credentials().get()

    def _get_token(self) -> str:
        credentials = self.get_credentials()
        token = base64.b64encode(f'{credentials["username"]}:{credentials["password"]}'.encode('ascii'))
        
        return token.decode('utf-8')
    
    def get_header(self) -> dict:
        return {
            "Authorization": f"Basic {self._get_token()}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        }
    
    def get(self) -> dict:
        return {"header": self.get_header(), "credentials": self.get_credentials()}
    

class SecurityZone():
    def __init__(self, name, service) -> None:
        self.name = name
        self.service = service
    
    def exists(self):
        pass

    def delete(self):
        pass

    def create(self, description: str, resources: list, owner: list = [], 
               sub_owner: list = [], owners_group: list = ["grp-g-apache_ranger_admin"]) -> dict:

        ranger = RangerConnection().connect()
        admins_users = owner + sub_owner

        security_zone = RangerSecurityZone()
        security_zone.name = self.name
        security_zone.description = description
        security_zone.adminUsers = admins_users
        security_zone.adminUserGroups = owners_group
        security_zone.auditUsers = admins_users
        security_zone.auditUserGroups = owners_group

        security_zone_service = RangerSecurityZoneService()
        security_zone_service.resources = resources
        
        security_zone.services = {self.service: security_zone_service}

        logger.info(f'Creating Security Zone {self.name}..')

        return ranger.create_security_zone(security_zone)

    def delete_ranger_default(self):
        policies = [
            'all - trinouser',
            'all - catalog',
            'all - function',
            'all - catalog, sessionproperty',
            'all - catalog, schema, procedure',
            'all - catalog, schema, table',
            'all - systemproperty',
            'all - catalog, schema, table, column',
            'all - catalog, schema'
        ]

        for policy in policies:
            policy_object = Policy(name=policy, service=self.service, zone_name=self.name)
            if policy_object.exists():
                policy_object.delete()


class Role():
    def __init__(self, name):
        self.name = name
        self.authentication = Authentication().get()
    
    def exists(self) -> bool:

        response = HttpRequest(
            url=f'{self.authentication["credentials"]["host"]}/service/public/v2/api/roles/name/{self.name}',
            type='GET',
            header=self.authentication["header"]
        ).request()

        return True if response.status_code == 200 else False

    def create(self) -> HttpRequest:

        response = HttpRequest(
            url=f'{self.authentication["credentials"]["host"]}/service/public/v2/api/roles',
            type='POST',
            header=self.authentication["header"],
            data=json.dumps({'name': self.name})
        ).request()

        return response


class User():
    def __init__(self, name) -> None:
        self.name = name
        self.authentication = Authentication().get()

    def exists(self) -> bool:

        response = HttpRequest(
            url=f'{self.authentication["credentials"]["host"]}/service/xusers/users/userName/{self.name}',
            type='GET',
            header=self.authentication["header"]
        ).request()

        return True if response.status_code == 200 else False


class Policy():
    def __init__(self, name, service, zone_name=None) -> None:
        self.name = name
        self.service = service
        self.zone_name = zone_name
        self.authentication = Authentication().get()

    def exists(self) -> bool:
        policy_exists = self.get()

        return True if policy_exists else False
    
    def get(self) -> dict:
        ranger = RangerConnection().connect()

        policies = ranger.find_policies(
            filter={'zoneName': self.zone_name}
            )
        
        exists = False
        for policy in policies:
            if policy.get('name') == self.name:
                exists = True
                break

        return policy if exists else None

    def add_role(self, role_name) -> HttpRequest:
        policy = self.get()
        policy['policyItems'][0]['roles'].append(role_name)

        response = HttpRequest(
            url=f'{self.authentication["credentials"]["host"]}/service/public/v2/api/policy/{policy["id"]}',
            type='PUT',
            header=self.authentication["header"],
            data=json.dumps(policy)
        ).request()

        return response

    def add_user(self, user_name) -> HttpRequest:
        policy = self.get()
        policy['policyItems'][0]['users'].append(user_name)

        response = HttpRequest(
            url=f'{self.authentication["credentials"]["host"]}/service/public/v2/api/policy/{policy["id"]}',
            type='PUT',
            header=self.authentication["header"],
            data=json.dumps(policy)
        ).request()

        return response

    def delete(self) -> HttpRequest:
        policy = self.get()

        response = HttpRequest(
            url=f'{self.authentication["credentials"]["host"]}/service/public/v2/api/policy/{policy["id"]}',
            type='DELETE',
            header=self.authentication["header"]
        ).request()

        return response

    def create(self, permissions, description=None, policy_type=RangerPolicy.POLICY_TYPE_ACCESS, \
               catalog=[], schema=[], tables=[], columns=[], roles=['admin-data-engineering'], \
               users=['svcpresto_lake', 'svcpresto']) -> dict:
        
        ranger = RangerConnection().connect()

        policy = RangerPolicy()
        policy.name = self.name
        policy.service = self.service
        policy.description = description
        policy.zoneName = self.zone_name
        policy.policyType = policy_type
        
        resources = {}
        resources['catalog'] = RangerPolicyResource({'values': catalog})

        if len(schema) > 0:
            resources['schema'] = RangerPolicyResource({'values': schema})

        if len(tables) > 0:
            resources['table'] = RangerPolicyResource({'values': tables})

        if len(columns) > 0:
            resources['column'] = RangerPolicyResource({'values': columns})

        policy.resources = resources
        policy_item = RangerPolicyItem()
        policy_item.roles = roles
        policy_item.users = users

        permissions_list = []
        for permission in permissions:
            permissions_list.append(RangerPolicyItemAccess({'type': permission}))
        
        policy_item.accesses = permissions_list
        policy.policyItems = [policy_item]

        return ranger.create_policy(policy=policy)


# security_zone = SecurityZone(name='billing', service='trino')
# security_zone.create(description='billing security zone', 
#                      resources=[{
#                         "catalog": ["billing"],
#                         "schema": ["*"],
#                         "table": ["*"],
#                         "column": ["*"]
#                     }], 
#                     owner=["u001185", "u000969"],
#                     sub_owner=["u001185", "u000969"])

# security_zone = SecurityZone(name='billing', service='trino')
# security_zone.delete_ranger_default()

# default_policies = [
#     {
#         "description": "Default - All tables permission",
#         "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
#         "catalog": ["billing"],
#         "schema": ["dbo"],
#         "tables": ["*"],
#         "columns": ["*"],
#         "roles": ["admin-data-engineering"],
#         "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
#         "permissions": [
#             "select", 
#             "insert", 
#             "create", 
#             "drop", 
#             "delete",
#             "use",
#             "alter",
#             "show",
#             "execute"
#         ]
#     },
#     {
#         "description": "Default - Only view on billing schema",
#         "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
#         "catalog": ["billing"],
#         "schema": ["dbo"],
#         "tables": [],
#         "columns": [],
#         "roles": ["admin-data-engineering", "grp-g-presto_users", "grp-g-datalake_users_r"],
#         "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
#         "permissions": [
#             "select", 
#             "use"
#         ]
#     },
#     {
#         "description": "Default - Only view on billing catalog",
#         "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
#         "catalog": ["billing"],
#         "schema": [],
#         "tables": [],
#         "columns": [],
#         "roles": ["admin-data-engineering", "grp-g-presto_users", "grp-g-datalake_users_r"],
#         "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
#         "permissions": [
#             "select", 
#             "use"
#         ]
#     },
#     {
#         "description": "Default - Only view on billing tables",
#         "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
#         "catalog": ["billing"],
#         "schema": ["dbo"],
#         "tables": ["*"],
#         "columns": [],
#         "roles": ["admin-data-engineering", "grp-g-presto_users", "grp-g-datalake_users_r"],
#         "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
#         "permissions": [
#             "select", 
#             "show",
#             "execute"
#         ]
#     }
# ]

# for policy in default_policies:
#     policy_object = Policy(name=policy['description'], service='trino', zone_name='billing')
#     policy_object.create(
#         description=policy['description'],
#         policy_type=policy['policy_type'],
#         catalog=policy['catalog'],
#         schema=policy['schema'],
#         tables=policy['tables'],
#         columns=policy['columns'],
#         roles=policy['roles'],
#         users=policy['users'],
#         permissions=policy['permissions']
#     )

# print(security_zone)

#role = Role(name='grp-g-presto_users').exists()

#role = Role(name='teste-rocha-rocha').create()

#print(role)

# user = User(name='u000736').exists()

#policy = Policy(name='all - catalog', workspace_name='barata_voa').delete_ranger_default()

# policy1 = Policy(name='Default - All tables permission', service='trino', zone_name='workspace_barata_voa')

# policy1.create(
#     description='This policy will apply permissions that is defined below for all tables on Workspace.',
#     policy_type=RangerPolicy.POLICY_TYPE_ACCESS,
#     catalog=['workspace'],
#     schema=['barata_voa'],
#     tables=['*'],
#     columns=['*'],
#     roles=['admin-data-engineering'],
#     users=['svcpresto_lake', 'svcpresto'],
#     permissions=[
#         'select', 
#         'insert', 
#         'create', 
#         'drop', 
#         'delete',
#         'use',
#         'alter',
#         'show',
#         'execute'
#     ]
# )

# policy1.delete()

# policy1.add_role(role_name="grp-g-presto_users")

# policy1.add_user(user_name="u000736")
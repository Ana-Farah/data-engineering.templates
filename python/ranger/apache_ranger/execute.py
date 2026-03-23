from ranger import SecurityZone, Policy, RangerPolicy

security_zone = SecurityZone(name='credit_card_account', service='trino')
security_zone.create(description='credit_card_account security zone', 
                     resources=[{
                        "catalog": ["credit_card_account"],
                        "schema": ["*"],
                        "table": ["*"],
                        "column": ["*"]
                    }], 
                    owner=["u001185", "u000969"],
                    sub_owner=["u001185", "u000969"],
                    owners_group=["grp-g-apache_ranger_admin","grp-g-trino_core-entity"],)

security_zone = SecurityZone(name='credit_card_account', service='trino')
security_zone.delete_ranger_default()

default_policies = [
    {
        "description": "Default - All tables permission",
        "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
        "catalog": ["credit_card_account"],
        "schema": ["dbo"],
        "tables": ["*"],
        "columns": ["*"],
        "roles": ["admin-data-engineering", "grp-g-trino_core-entity"],
        "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
        "permissions": [
            "select", 
            "insert", 
            "create", 
            "drop", 
            "delete",
            "use",
            "alter",
            "show",
            "execute"
        ]
    },
    {
        "description": "Default - Only view on credit card account schema",
        "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
        "catalog": ["credit_card_account"],
        "schema": ["dbo"],
        "tables": [],
        "columns": [],
        "roles": ["admin-data-engineering", "grp-g-presto_users", "grp-g-datalake_users_r", "grp-g-trino_core-entity"],
        "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
        "permissions": [
            "select", 
            "use"
        ]
    },
    {
        "description": "Default - Only view on credit card account catalog",
        "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
        "catalog": ["credit_card_account"],
        "schema": [],
        "tables": [],
        "columns": [],
        "roles": ["admin-data-engineering", "grp-g-presto_users", "grp-g-datalake_users_r", "grp-g-trino_core-entity"],
        "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
        "permissions": [
            "select", 
            "use"
        ]
    },
    {
        "description": "Default - Only view on credit card account tables",
        "policy_type": RangerPolicy.POLICY_TYPE_ACCESS,
        "catalog": ["credit_card_account"],
        "schema": ["dbo"],
        "tables": ["*"],
        "columns": [],
        "roles": ["admin-data-engineering", "grp-g-presto_users", "grp-g-datalake_users_r", "grp-g-trino_core-entity"],
        "users": ["svcpresto_lake", "svcpresto", "u001185", "u000969"],
        "permissions": [
            "select", 
            "show",
            "execute"
        ]
    }
]

for policy in default_policies:
    policy_object = Policy(name=policy['description'], service='trino', zone_name='credit_card_account')
    policy_object.create(
        description=policy['description'],
        policy_type=policy['policy_type'],
        catalog=policy['catalog'],
        schema=policy['schema'],
        tables=policy['tables'],
        columns=policy['columns'],
        roles=policy['roles'],
        users=policy['users'],
        permissions=policy['permissions']
    )
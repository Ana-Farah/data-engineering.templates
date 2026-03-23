import requests, base64
from getpass import getpass
from datetime import datetime, timedelta

DATALAKE_CATALOGS = [
    "trusted",
    "trusted_zone",
    "refined",
    "refined_zone",
    "hive",
]

# fulfill
servicenow_id = "RITM1232901"
delta_days = 366
mask_resource = "workspace.credit_risk.de_para_boavista_serasa.cpf".lower().split(",")
users = "u004266".lower().split(",")
roles = []  #'grp-g-presto_users', 'grp-g-datalake_users_R'

user = ""
pwd = ""
url = "https://ranger-trino.de.in.devneon.com.br"


def get_credentials(user: str, pwd: str):
    credential = base64.b64encode(bytes(f"{user}:{pwd}", "utf-8")).decode("utf-8")
    headers = {"accept": "application/json", "Authorization": f"Basic {credential}"}
    return headers


def get_zone_name(catalog, schema):
    if catalog in DATALAKE_CATALOGS:
        return schema
    if catalog == "workspace":
        return f"workspace_{schema}"
    else:
        return catalog


headers = get_credentials(user, pwd)

for resource in mask_resource:
    catalog, schema, table, column = resource.split(".")
    zone_name = get_zone_name(catalog, schema)
    print(f"catalog: {catalog}, schema: {schema}, table: {table}, column: {column}")
    print(f"zone_name: {zone_name}")
    print(f"users: {users}")
    print(f"servicenow_id: {servicenow_id}")
    mask_policy = {
        "isEnabled": True,
        "service": "trino",
        "name": f"{catalog}.{schema}.{table}.{column}.{servicenow_id}",
        "policyType": 1,
        "policyPriority": 1,
        "description": f"Policy for {column} column, {table} table.",
        "isAuditEnabled": True,
        "resources": {
            "schema": {"values": [schema], "isExcludes": False, "isRecursive": False},
            "catalog": {"values": [catalog], "isExcludes": False, "isRecursive": False},
            "column": {"values": [column], "isExcludes": False, "isRecursive": False},
            "table": {"values": [table], "isExcludes": False, "isRecursive": False},
        },
        "policyItems": [],
        "denyPolicyItems": [],
        "allowExceptions": [],
        "denyExceptions": [],
        "dataMaskPolicyItems": [
            {
                "accesses": [{"type": "select", "isAllowed": True}],
                "users": users,
                "groups": [],
                "roles": roles,
                "conditions": [],
                "delegateAdmin": False,
                "dataMaskInfo": {
                    "dataMaskType": "MASK_NONE"  # MASK_NONE | MASK_HASH
                },
            }
        ],
        "rowFilterPolicyItems": [],
        "serviceType": "trino",
        "options": {},
        "validitySchedules": [
            {
                "startTime": datetime.strftime(datetime.now(), "%Y/%m/%d 00:00:00"),
                "endTime": datetime.strftime(
                    datetime.now() + timedelta(delta_days), "%Y/%m/%d 00:00:00"
                ),
                "timeZone": "Brazil/East",
                "recurrences": [],
            }
        ],
        "policyLabels": [],
        "zoneName": zone_name,
        "isDenyAllElse": False,
    }
    try:
        response = requests.post(
            f"{url}/service/plugins/policies", headers=headers, json=mask_policy
        )
        print(f"Status of requested code for mask policy: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

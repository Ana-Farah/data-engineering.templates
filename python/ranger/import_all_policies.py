import requests
from typing import List
import base64
from dotenv import load_dotenv
import os
import json
from datetime import datetime

DESTINATION_URL = "https://ranger-trino-new.de.in.devneon.com.br"
POLICY_DIR = "policies"
load_dotenv()


def get_credentials(user: str, pwd: str):
    credential = base64.b64encode(bytes(f"{user}:{pwd}", "utf-8")).decode("utf-8")

    headers = {"accept": "application/json", "Authorization": f"Basic {credential}"}

    return headers


def create_zone(url: str, headers: dict, dict_zone: dict):
    dict_zone.pop("id", None)
    try:
        response = requests.post(
            f"{url}/service/zones/zones", headers=headers, json=dict_zone
        )
        response.raise_for_status()
        print(f"Created security zone: {dict_zone.get('name')}")
        return True
    except requests.exceptions.HTTPError:
        print("Zone already exists")
        return False


def delete_default_policy(url: str, headers: dict, dict_zone: dict):
    r_policy = requests.get(
        f"{url}/service/plugins/policies?zoneName={dict_zone.get('name')}",
        headers=headers,
    )
    if r_policy.status_code == 200:
        for policy in r_policy.json()["policies"]:
            policy_id = policy.get("id")

            response = requests.delete(
                f"{url}/service/plugins/policies/{policy_id}", headers=headers
            )

            print(
                f"Status of delete default policy id: {policy_id}: {response.status_code}"
            )


def create_policy(url: str, headers: dict, policies: List[dict]):
    ts_start = datetime.now()

    for policy in policies:
        new_policy = {
            "isEnabled": policy.get("isEnabled"),
            "service": policy.get("service"),
            "zoneName": policy.get("zoneName"),
            "name": policy.get("name"),
            "policyType": policy.get("policyType"),
            "policyPriority": policy.get("policyPriority"),
            "description": policy.get("description"),
            "isAuditEnabled": policy.get("isAuditEnabled"),
            "resources": policy.get("resources"),
            "policyItems": policy.get("policyItems"),
            "denyPolicyItems": policy.get("denyPolicyItems"),
            "allowExceptions": policy.get("allowExceptions"),
            "denyExceptions": policy.get("denyExceptions"),
            "dataMaskPolicyItems": policy.get("dataMaskPolicyItems"),
            "rowFilterPolicyItems": policy.get("rowFilterPolicyItems"),
        }

        try:
            response = requests.post(
                f"{url}/service/plugins/policies", headers=headers, json=new_policy
            )
            response.raise_for_status()
            print(f"Status of creation policy for catalog : {response.status_code}")
        except requests.exceptions.HTTPError:
            print("Policy already exists")
            continue

    print("import time: ", datetime.now() - ts_start)


print("executing in host: ", DESTINATION_URL)
ts_start = datetime.now()
print("startime is: ", ts_start)

headers = get_credentials(
    os.environ.get("RANGER_USERNAME"), os.environ.get("RANGER_PASSWORD")
)

security_zones = json.load(open("security_zones.json"))

for zone in security_zones:
    try:
        policies = json.load(open(f"{POLICY_DIR}/{zone.get('name')}.json"))
    except FileNotFoundError:
        print(f"No policies to import for {zone.get('name')}")
        continue

    created_zone = create_zone(DESTINATION_URL, headers, zone)

    if created_zone:
        delete_default_policy(DESTINATION_URL, headers, zone)
    create_policy(DESTINATION_URL, headers, policies)

print("Done!")
print("import time: ", datetime.now() - ts_start)

import requests
import base64
from dotenv import load_dotenv
import os


load_dotenv()

HASH_FUNCTION = os.environ.get("HASH_FUNCTION")


def get_credentials(user: str, pwd: str):
    credential = base64.b64encode(bytes(f"{user}:{pwd}", "utf-8")).decode("utf-8")

    headers = {"accept": "*/*", "Authorization": f"Basic {credential}"}

    return headers


def update_mask_policy(policy):
    data_policy_items = policy.get("dataMaskPolicyItems")

    new_policy_items = []

    should_update = False

    if data_policy_items:
        for item in data_policy_items:
            if item.get("dataMaskInfo") == {"dataMaskType": "MASK_HASH"}:
                mask_column = policy["resources"]["column"]["values"][0]

                custom_mask_info = {
                    "dataMaskInfo": {
                        "dataMaskType": "CUSTOM",
                        "valueExpr": f"trusted.dataplatform.{HASH_FUNCTION}({mask_column})",
                    }
                }

                new_item = item.copy()

                new_item.update(custom_mask_info)

                new_policy_items.append(new_item)

                should_update = True

            else:
                new_policy_items.append(item)

        if should_update:
            policy_id = policy.get("id")

            new_policy = policy.copy()

            new_policy.update({"dataMaskPolicyItems": new_policy_items})

            response = requests.put(
                f"{url}/service/plugins/policies/{policy_id}",
                headers=headers,
                json=new_policy,
            )

            response.raise_for_status()

            print(f"Policy {policy.get('name')} updated")


headers = get_credentials(
    os.environ.get("RANGER_USERNAME"), os.environ.get("RANGER_PASSWORD")
)

url = os.environ.get("RANGER_HOST")

print("executing in host: ", url)

headers = get_credentials(
    os.environ.get("RANGER_USERNAME"), os.environ.get("RANGER_PASSWORD")
)

response = requests.get(f"{url}/service/zones/zones", headers=headers)

data = response.json()

assert data.get("totalCount") == data.get(
    "resultSize"
), "We should get all data zones at once"

security_zones = data.get("securityZones")

security_zones.append({"name": None})

for zone in security_zones:
    zone_name = zone.get("name")

    zone_filter = ""

    if zone_name:
        zone_filter = f"&zoneName={zone_name}"

    response = requests.get(
        f"{url}/service/plugins/policies/exportJson?serviceName=trino&checkPoliciesExists=true{zone_filter}",
        headers=headers,
    )
    response.raise_for_status()

    data = response.json()

    for policy in data.get("policies"):
        if policy.get("policyType") == 1:
            print(f"checking policy: {policy.get('name')}")

            try:
                update_mask_policy(policy)
            except:
                print(f"Error updating policy: {policy.get('name')}")
                raise

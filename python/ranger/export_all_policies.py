import requests
import base64
from getpass import getpass
from dotenv import load_dotenv
import os
import json
from time import sleep

load_dotenv()


def get_credentials(user: str, pwd: str):
    credential = base64.b64encode(bytes(f"{user}:{pwd}", "utf-8")).decode("utf-8")
    headers = {"accept": "application/json", "Authorization": f"Basic {credential}"}
    return headers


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

json.dump(security_zones, open("security_zones.json", "w"), indent=4)

headers.update({"accept": "*/*"})

for zone in security_zones:
    zone_name = zone.get("name")
    print(f"Exporting {zone_name} policies")
    try:
        response = requests.get(
            f"{url}/service/plugins/policies/exportJson?serviceName=trino&zoneName={zone_name}&checkPoliciesExists=true",
            headers=headers,
        )
        data = response.json().get("policies")
        if data:
            json.dump(data, open(f"policies/{zone_name}.json", "w"), indent=4)
            print("Exported!")
        else:
            print("No policies to export")
    except Exception as e:
        print(f"Error exporting {zone_name}: {e}")

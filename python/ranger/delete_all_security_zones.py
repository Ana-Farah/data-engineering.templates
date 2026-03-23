import requests
from typing import List
import base64
from getpass import getpass
from dotenv import load_dotenv
import os
import json
from time import sleep
from datetime import datetime

DESTINATION_URL = "https://ranger-trino-new.de.in.devneon.com.br"
POLICY_DIR = "policies"


def get_credentials(user: str, pwd: str):
    credential = base64.b64encode(bytes(f"{user}:{pwd}", "utf-8")).decode("utf-8")
    headers = {"accept": "application/json", "Authorization": f"Basic {credential}"}
    return headers


load_dotenv()

headers = get_credentials(
    os.environ.get("RANGER_USERNAME"), os.environ.get("RANGER_PASSWORD")
)

response = requests.get(f"{DESTINATION_URL}/service/zones/zones", headers=headers)

data = response.json()

for zone in data.get("securityZones"):
    zone_id = zone.get("id")

    headers.update({"accept": ""})

    response = requests.delete(
        f"{DESTINATION_URL}/service/zones/zones/{zone_id}", headers=headers
    )

    response.raise_for_status()

    print(response)

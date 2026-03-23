import os
from enum import Enum
from typing import Union

import boto3
from dotenv import find_dotenv, load_dotenv
from botocore.client import BaseClient

load_dotenv(find_dotenv(), override=True)


class AWSRegion(str, Enum):
    US_EAST_1 = "us-east-1"
    SA_EAST_1 = "sa-east-1"


class RegionChoice(str, Enum):
    US = "us"
    SA = "sa"


class AWSClient:
    DEFAULT_AWS_ACCOUNT_ID = "707388649197"

    def __init__(self):
        # Obs.: Renomeie o arquivo ".env.example" que está na pasta deste arquivo para ".env" e defina suas credenciais dentro dele.
        self.aws_access_key_id = os.environ.get("AWS_ACCESS_KEY_ID")
        self.aws_secret_access_key = os.environ.get("AWS_SECRET_ACCESS_KEY")
        self.aws_session_token = os.environ.get("AWS_SESSION_TOKEN")
        self.aws_account_id = os.environ.get("AWS_SECRET_ACCOUNT_ID")  # data
        self.us_region_name = AWSRegion.US_EAST_1.value
        self.sa_region_name = AWSRegion.SA_EAST_1.value

        # valida as env var, e instancia os clientes quicksight
        self._validate_vars()
        self.sa_client = self._generate_quicksight_client(RegionChoice.SA)
        self.us_client = self._generate_quicksight_client(RegionChoice.US)

    def _generate_quicksight_client(
        self, region: Union[RegionChoice, str] = RegionChoice.SA
    ) -> BaseClient:
        if region == RegionChoice.US:
            print(f"Creating client for {self.us_region_name} region")
            region_name = self.us_region_name
        elif region == RegionChoice.SA:
            print(f"Creating client for {self.sa_region_name} region")
            region_name = self.us_region_name
        else:
            raise ValueError(
                f"Unknown region: {region}, has to be one of: {', '.join(c.value for c in RegionChoice)} "
            )
        return boto3.client(
            "quicksight",
            region_name=region_name,
            aws_access_key_id=self.aws_access_key_id,
            aws_secret_access_key=self.aws_secret_access_key,
            aws_session_token=self.aws_session_token,
        )

    def _validate_vars(self):
        if not self.aws_access_key_id:
            raise ValueError("aws_access_key_id not found in .env file")
        elif not self.aws_secret_access_key:
            raise ValueError("aws_secret_access_key not found in .env file")
        elif not self.aws_session_token:
            raise ValueError("aws_session_token not found in .env file")
        elif not self.aws_account_id:
            self.aws_account_id = AWSClient.DEFAULT_AWS_ACCOUNT_ID
            print(
                f"aws_account_id not found in .env file, using default value {self.aws_account_id}"
            )
        else:
            print("all aws env vars are ok")

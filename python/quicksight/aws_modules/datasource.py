from pprint import pprint

from .aws_client import AWSClient
from .permissions_utils import PermissionsActions, PermissionsMode


class Datasource:
    def __init__(self, id: str, aws_client: AWSClient, name: str | None = None):
        self.name = name
        self.id = id
        self.sa_client = aws_client.sa_client
        self.aws_account_id = aws_client.aws_account_id

    @staticmethod
    def list_all(aws_client: AWSClient) -> list[dict]:
        paginator = aws_client.sa_client.get_paginator("list_data_sources")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
        )
        datasources = []
        for page in response_iterator:
            for datasource in page["DataSources"]:
                print(
                    f"datasource ID: {datasource['DataSourceId']}, Nome: {datasource['Name']}, Type: {datasource['Type']}, Status: {datasource['Status']}, DataSourceParameters: {datasource['DataSourceParameters']}"
                )
                datasources.append(datasource)

        return datasources

    def update_permissions(
        self,
        principal_id: str,
        actions: PermissionsActions,
        permissions_mode: PermissionsMode,
        custom_actions: list[str | None] = [],
    ) -> str:
        params: dict[str, list | str] = {
            "AwsAccountId": self.aws_account_id,  # type: ignore
            "DataSourceId": self.id,
        }
        secondary_params = [
            {
                "Principal": principal_id,
                "Actions": actions,
            }
        ]
        if len(custom_actions):
            print(f"overriding actions with custom_actions {custom_actions}")
            secondary_params = [
                {
                    "Principal": principal_id,
                    "Actions": custom_actions,
                }
            ]

        if permissions_mode == PermissionsMode.REVOKE:
            print(f"revoking permissions for dataset {self.id} ...")
            params["RevokePermissions"] = secondary_params
        else:
            print(f"granting permissions for dataset {self.id} ...")
            params["GrantPermissions"] = secondary_params

        response = self.sa_client.update_data_source_permissions(**params)
        pprint(response)
        return response["Status"]

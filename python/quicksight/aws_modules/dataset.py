from pprint import pprint

from .aws_client import AWSClient
from .dashboard import Dashboard
from .permissions_utils import PermissionsActions
from .permissions_utils import PermissionsMode


class Dataset:
    def __init__(self, id: str, aws_client: AWSClient, name: str | None = None):
        self.name = name
        self.id = id
        self.sa_client = aws_client.sa_client
        self.aws_account_id = aws_client.aws_account_id

    @staticmethod
    def list_all(aws_client: AWSClient) -> list[str]:
        paginator = aws_client.sa_client.get_paginator("list_data_sets")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
        )
        dataset_ids = []
        for page in response_iterator:
            for dataset in page["DataSetSummaries"]:
                print(
                    f"dataset ID: {dataset['DataSetId']}, Nome: {dataset['Name']}, ImportMode: {dataset['ImportMode']}"
                )
                dataset_ids.append(dataset["DataSetId"])
        return dataset_ids

    def update_permissions(
        self,
        principal_id: str,
        actions: PermissionsActions,
        permissions_mode: PermissionsMode,
        custom_actions: list[str | None] = [],
    ) -> str:
        params: dict[str, list | str] = {
            "AwsAccountId": self.aws_account_id,  # type: ignore
            "DataSetId": self.id,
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

        response = self.sa_client.update_data_set_permissions(**params)
        pprint(response)
        return response["Status"]

    @staticmethod
    def set_datasets_permissions_per_dashboard(
        aws_client: AWSClient,
        dashboard_id: str,
        principal_id: str,
        is_all_privileges: bool = False,
        custom_actions: list[str | None] = [],
    ):
        if is_all_privileges:
            actions = PermissionsActions.DATASET_ALL_PRIVILEGES
        else:
            actions = PermissionsActions.DATASET_READ
        datasets = Dashboard(
            id=dashboard_id, aws_client=aws_client
        ).get_linked_datasets()
        if len(datasets):
            for dataset_arn in datasets:
                dataset_id = dataset_arn.split("/")[-1]
                print(f"dataset_id {dataset_id}")
                Dataset(id=dataset_id, aws_client=aws_client).update_permissions(
                    principal_id=principal_id,
                    actions=actions,
                    permissions_mode=PermissionsMode.GRANT,
                    custom_actions=custom_actions,
                )
            print("finish dataset permissions")
        else:
            print("no dataset found")

from pprint import pprint

from .aws_client import AWSClient
from .permissions_utils import PermissionsActions, PermissionsMode


class Dashboard:
    def __init__(self, id: str, aws_client: AWSClient, name: str | None = None):
        self.name = name
        self.id = id
        self.sa_client = aws_client.sa_client
        self.aws_account_id = aws_client.aws_account_id

    @staticmethod
    def list_all(aws_client: AWSClient) -> list[str]:
        paginator = aws_client.us_client.get_paginator("list_dashboards")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
        )
        dashboard_ids = []
        for page in response_iterator:
            print(page)
            for dashboard in page["DashboardSummaryList"]:
                print(
                    f"Dashboard ID: {dashboard['DashboardId']}, Nome: {dashboard['Name']}"
                )
                dashboard_ids.append(dashboard["DashboardId"])

        return dashboard_ids

    def update_permissions(
        self,
        principal_id: str,
        actions: PermissionsActions,
        permissions_mode: PermissionsMode,
        custom_actions: list[str | None] = [],
    ) -> str:
        params: dict[str, list | str] = {
            "AwsAccountId": self.aws_account_id,  # type: ignore
            "DashboardId": self.id,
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
            print(f"revoking permissions for dashboard {self.id} ...")
            params["RevokePermissions"] = secondary_params
        else:
            print(f"granting permissions for dashboard {self.id} ...")
            params["GrantPermissions"] = secondary_params

        response = self.sa_client.update_dashboard_permissions(**params)
        pprint(response)
        return response["Status"]

    def get_user_principal_ids(self) -> tuple:
        response = self.sa_client.describe_dashboard_permissions(
            AwsAccountId=self.aws_account_id, DashboardId=self.id
        )
        users = []
        all_actions = []
        permissions = response["Permissions"]
        for permission in permissions:
            user = permission["Principal"]
            users.append(user)
            actions = permission["Actions"]
            all_actions.append(tuple(actions))

        print(f"{len(users)} users on dashboard {self.id}")
        return users, all_actions

    def get_linked_datasets(self) -> list[str]:
        datasets = []
        try:
            response = self.sa_client.describe_dashboard(
                AwsAccountId=self.aws_account_id, DashboardId=self.id
            )
            datasets = response["Dashboard"]["Version"]["DataSetArns"]
            print(f"Datasets no dashboard {self.id}: {datasets}")
        except Exception as e:
            print(f"Erro: {e}")

        return datasets

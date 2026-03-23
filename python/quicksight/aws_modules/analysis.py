from pprint import pprint
from .aws_client import AWSClient
from .permissions_utils import PermissionsActions, PermissionsMode


class Analysis:
    def __init__(self, id: str, aws_client: AWSClient, name: str | None = None):
        self.name = name
        self.id = id
        self.sa_client = aws_client.sa_client
        self.aws_account_id = aws_client.aws_account_id

    @staticmethod
    def list_all(aws_client: AWSClient) -> list[str]:
        paginator = aws_client.sa_client.get_paginator("search_analyses")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
        )

        analyses_ids = []
        for page in response_iterator:
            for analysis in page["AnalysisSummaryList"]:
                print(
                    f"analysis ID: {analysis['AnalysisId']}, Nome: {analysis['Name']}, Status: {dataset['Status']}"
                )
                analyses_ids.append(analysis["AnalysisId"])
        return analyses_ids

    @staticmethod
    def list_all_by_owner(aws_client: AWSClient, owner_principal_id: str) -> list[str]:
        paginator = aws_client.sa_client.get_paginator("search_analyses")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            Filters=[
                {
                    "Operator": "StringEquals",
                    "Name": "QUICKSIGHT_OWNER",
                    "Value": owner_principal_id,
                },
            ],
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
        )

        analyses_ids = []
        for page in response_iterator:
            for analysis in page["AnalysisSummaryList"]:
                print(
                    f"analysis ID: {analysis['AnalysisId']}, Nome: {analysis['Name']}, Status: {dataset['Status']}"
                )
                analyses_ids.append(analysis["AnalysisId"])
        return analyses_ids

    def update_permissions(
        self,
        principal_id: str,
        actions: PermissionsActions,
        permissions_mode: PermissionsMode,
        custom_actions: list[str | None] = [],
    ) -> str:
        params = {
            "AwsAccountId": self.aws_account_id,
            "AnalysisId": self.id,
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
            print(f"revoking permissions for analysis {self.id} ...")
            params["RevokePermissions"] = secondary_params
        else:
            print(f"granting permissions for analysis {self.id} ...")
            params["GrantPermissions"] = secondary_params

        response = self.sa_client.update_analysis_permissions(**params)
        pprint(response)
        return response["Status"]

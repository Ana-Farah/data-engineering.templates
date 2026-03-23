from enum import Enum
from collections import UserList
from pprint import pprint

from .aws_client import AWSClient


class PermissionsMode(str, Enum):
    GRANT = "GRANT"
    REVOKE = "REVOKE"


class ActionList(UserList):
    PREFIX = "quicksight:"  # Prefixo obrigatório para todas as instâncias

    def __init__(self, iterable):
        prefixed_items = [f"{self.PREFIX}{item}" for item in iterable]
        super().__init__(prefixed_items)


# TODO: verificar se as permissões são suficientes e corretas
class PermissionsActions(Enum):
    CUSTOM_ACTIONS = []
    ANALYSIS_ALL_PRIVILEGES = ActionList(
        [
            "RestoreAnalysis",
            "UpdateAnalysisPermissions",
            "DeleteAnalysis",
            "QueryAnalysis",
            "DescribeAnalysisPermissions",
            "DescribeAnalysis",
            "UpdateAnalysis",
        ]
    )
    DASHBOARD_READ = ["DescribeDashboard", "ListDashboardVersions", "QueryDashboard"]
    DASHBOARD_ALL_PRIVILEGES = ActionList(
        [
            "DescribeDashboard",
            "ListDashboardVersions",
            "UpdateDashboardPermissions",
            "QueryDashboard",
            "UpdateDashboard",
            "DeleteDashboard",
            "DescribeDashboardPermissions",
            "UpdateDashboardPublishedVersion",
        ]
    )
    DATASOURCE_ALL_PRIVILEGES = ActionList(
        [
            "UpdateDataSourcePermissions",
            "DescribeDataSourcePermissions",
            "PassDataSource",
            "DescribeDataSource",
            "DeleteDataSource",
            "UpdateDataSource",
        ]
    )
    DATASET_ALL_PRIVILEGES = ActionList(
        [
            "DescribeDataSet",
            "DescribeDataSetPermissions",
            "PassDataSet",
            "DescribeIngestion",
            "ListIngestions",
            "UpdateDataSet",
            "DeleteDataSet",
            "CreateIngestion",
            "CancelIngestion",
            "UpdateDataSetPermissions",
            "PutDataSetRefreshProperties",
            "UpdateRefreshSchedule",
            "DeleteRefreshSchedule",
            "DeleteDataSetRefreshProperties",
            "CreateRefreshSchedule",
            "DescribeRefreshSchedule",
            "ListRefreshSchedules",
            "DescribeDataSetRefreshProperties",
        ]
    )
    DATASET_READ = ActionList(
        [
            "DescribeDataSet",
            "DescribeDataSetPermissions",
            "PassDataSet",
            "DescribeRefreshSchedule",
            "ListRefreshSchedules",
            "DescribeDataSetRefreshProperties",
        ]
    )


class CustomPermission:
    @staticmethod
    def list_all(aws_client: AWSClient) -> list[dict]:
        paginator = aws_client.sa_client.get_paginator("list_custom_permissions")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
        )
        all_custom_permissions = []
        for page in response_iterator:
            for clist in page["CustomPermissionsList"]:
                pprint(clist)
                all_custom_permissions.append(clist)
        return all_custom_permissions

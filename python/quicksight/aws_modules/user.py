from pprint import pprint

from .aws_client import AWSClient


class User:
    prefix = "OktaSSO"
    pa_prefix = f"{prefix}_PeopleAnalytics"

    def __init__(
        self,
        namespace: str,
        aws_client: AWSClient,
        username: str,
        id: str | None = None,
    ):
        self.username = username
        self.namespace = namespace
        self.id = id
        self.us_client = aws_client.us_client
        self.aws_account_id = aws_client.aws_account_id

    @staticmethod
    def list_all(aws_client, namespace: str) -> list:
        paginator = aws_client.us_client.get_paginator("list_users")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            Namespace=namespace,
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
        )
        users = []
        for page in response_iterator:
            for user in page["UserList"]:
                print(f"Username: {user['UserName']}, Principal: {user['PrincipalId']}")
                users.append(user["UserName"])
        return users

    @classmethod
    def generate_usernames(cls, principal_ids: list[str]) -> list[str]:
        """
        Given a list of PrincipalIds, generate a list of usernames for People Analytics and default namespaces
        For example, given ["arn:aws:quicksight:sa-east-1:123456789012:user/OktaSSO_PeopleAnalytics/user.email@neon.com.br"],
        this function will return ["OktaSSO_PeopleAnalytics/user.email@neon.com.br", "OktaSSO/user.email@neon.com.br"].
        """
        usernames = []
        for principal_id in principal_ids:

            email = principal_id.split("/")[-1]
            usernames.append(f"{cls.pa_prefix}/{email}")
            usernames.append(f"{cls.prefix}/{email}")
        return usernames

    def update_custom_permission(self, custom_permissions_name: str):
        response = self.us_client.update_user_custom_permission(
            UserName=self.username,
            AwsAccountId=self.aws_account_id,
            Namespace=self.namespace,
            CustomPermissionsName=custom_permissions_name,
        )
        pprint(response)

    def describe(self):
        response = self.us_client.describe_user(
            UserName=self.username,
            AwsAccountId=self.aws_account_id,
            Namespace=self.namespace,
        )
        return response

    def delete(self):
        response = self.us_client.delete_user(
            UserName=self.username,
            AwsAccountId=self.aws_account_id,
            Namespace=self.namespace,
        )
        pprint(response)


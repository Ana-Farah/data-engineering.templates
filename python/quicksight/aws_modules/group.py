from pprint import pprint
import botocore

from .aws_client import AWSClient


class Group:
    def __init__(
        self,
        name: str,
        aws_client: AWSClient,
        namespace: str,
        id: str | None = None,
    ):
        self.name = name
        self.namespace = namespace
        self.id = id
        self.us_client = aws_client.us_client
        self.aws_account_id = aws_client.aws_account_id

    @staticmethod
    def list_all(aws_client: AWSClient, namespace: str) -> None:
        paginator = aws_client.us_client.get_paginator("list_groups")
        response_iterator = paginator.paginate(
            AwsAccountId=aws_client.aws_account_id,
            PaginationConfig={"MaxItems": 100, "PageSize": 100},
            Namespace=namespace,
        )

        for page in response_iterator:
            for group in page["GroupList"]:
                print(f"Group ID: {group['PrincipalId']}, Nome: {group['GroupName']}")

    @staticmethod
    def create_group(
        aws_client: AWSClient,
        namespace: str,
        group_name: str,
        description: str,
    ) -> str:
        try:
            response = aws_client.us_client.create_group(
                GroupName=group_name,
                Description=description,
                AwsAccountId=aws_client.aws_account_id,
                Namespace=namespace,
            )
            pprint(response)
        except botocore.exceptions.ClientError as e:
            if e.response["Error"]["Code"] == "ResourceExistsException":
                print(f"group {group_name} already exists")
                response = aws_client.us_client.describe_group(
                    GroupName=group_name,
                    AwsAccountId=aws_client.aws_account_id,
                    Namespace=namespace,
                )
                pprint(response)
            else:
                raise e

        return response["Group"]["Arn"]

    @staticmethod
    def delete_group(aws_client: AWSClient, namespace: str, group_name: str):
        response = aws_client.us_client.delete_group(
            GroupName=group_name,
            AwsAccountId=aws_client.aws_account_id,
            Namespace=namespace,
        )
        pprint(response)
        return response["Status"]

    def get_details(self) -> dict:
        if not self.name:
            raise ValueError("Group name not provided")
        response = self.us_client.describe_group(
            GroupName=self.name,
            AwsAccountId=self.aws_account_id,
            Namespace=self.namespace,
        )
        pprint(response)
        return response

    def list_members(self) -> dict:
        paginator = self.us_client.get_paginator("list_group_memberships")
        response_iterator = paginator.paginate(
            GroupName=self.name,
            AwsAccountId=self.aws_account_id,
            Namespace=self.namespace,
            PaginationConfig={
                "MaxItems": 100,
                "PageSize": 100,
            },
        )
        members = []
        for page in response_iterator:
            for member in page["GroupMemberList"]:
                print(f"Member Arn: {member['Arn']}, Nome: {member['MemberName']}")
                members.append(member["MemberName"])
        return members

    def search_for_member(self, username: str) -> str:
        if not self.name:
            raise ValueError("Group name not provided")
        response = self.us_client.describe_group_membership(
            MemberName=username,
            GroupName=self.name,
            AwsAccountId=self.aws_account_id,
            Namespace=self.namespace,
        )
        return response["GroupMember"]["Arn"]

    def add_members(self, usernames: list[str]) -> dict:
        failed: list[str] = []
        successful: list[str] = []
        for username in usernames:
            try:
                response = self.us_client.create_group_membership(
                    MemberName=username,
                    GroupName=self.name,
                    AwsAccountId=self.aws_account_id,
                    Namespace=self.namespace,
                )
                print(f"status: {response['Status']}")
                print(f"Added {username} to {self.name}")
                successful.append(username)
            except botocore.exceptions.ClientError as e:
                if e.response["Error"]["Code"] == "ResourceNotFoundException":
                    print(f"Failed to add {username} to {self.name}")
                    failed.append(username)
                else:
                    print(e)
        return {"successful": successful, "failed": failed}

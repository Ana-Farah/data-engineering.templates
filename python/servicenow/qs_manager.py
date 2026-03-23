def user_search(user_name: str, aws_access_key: str, aws_secret_access: str):
    import boto3

    namespace = 'default'
    aws_account_id = 'ASIA2JM5GF3WSEQNB73Q'
    aws_secret_access = '3qSZpD0SjA/wD1s+mKRl7YYpnF7jPCVLeGaq1CmV'
    iam_arn = 'arn:aws:iam::ASIA2JM5GF3WSEQNB73Q:role/OktaSSO'
    client = boto3.client('quicksight',
                          aws_access_key_id = aws_access_key,
                          aws_secret_access_key = aws_secret_access,
                          region_name = 'us-east-1'
                          )

    response = client.describe_user(
        UserName = 'OktaSSO/{}'.format(user_name),
        AwsAccountId = aws_account_id,
        Namespace = namespace
        )
    
    if response.get('Status') == 200:
        if response['User'].get('Role') == 'AUTHOR':
            client.update_user(
                UserName = 'OktaSSO/{}'.format(user_name),
                AwsAccountId = aws_account_id,
                Namespace = namespace,
                Email = user_name,
                Role = 'READER',
                CustomPermissionsName = 'USER_AUTHOR_DEFAULT'
            )
    else:
        client.register_user(
            IdentityType = 'IAM',
            Email = user_name,
            UserRole = 'AUTHOR',
            AwsAccountId = aws_account_id,
            IamArn = iam_arn,
            SessionName = user_name,
            Namespace = namespace,
            CustomPermissionsName = 'USER_AUTHOR_DEFAULT'   
        )
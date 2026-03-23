from pprint import pprint

from aws_modules import AWSClient, update_packages

update_packages()
# Obs.: Renomeie o arquivo ".env.example" que está na pasta deste arquivo para ".env" e defina suas credenciais dentro dele.
aws_client = AWSClient()
aws_account_id = "ASIA2JM5GF3WSEQNB73Q"
quicksight_client = "707388649197"


prefixo_username = "OktaSSO_PeopleAnalytics"
user_email = "leandro.dantas@neon.com.br"
namespace = "people_analytics"
role = "READER"
custom_permissions_name = "USER_AUTHOR_DEFAULT"                      


response = quicksight_client.update_user(
    UserName=f"{prefixo_username}/{user_email}",
    AwsAccountId=aws_account_id,
    Namespace=namespace,
    Email=user_email,
    Role=role,
    CustomPermissionsName=custom_permissions_name,
)
pprint(response)
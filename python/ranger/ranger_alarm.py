import pyodbc, json, boto3
from datetime import datetime

def get_mysql_credentials():
    secret_name = 'prod/engenhariadedados/ranger/chart'
    client = boto3.client('secretsmanager', region_name='sa-east-1')
    response = client.get_secret_value(SecretId=secret_name)
    secret = json.loads(response['SecretString'])
    return secret

def mysql_connect():
    secret = get_mysql_credentials()
    driver = '{MySQL}'
    host_name = secret['mysql_host']
    database_name = secret['mysql_dbName']
    user_name = secret['mysql_user']
    user_password = secret['mysql_password']
    cnxn = pyodbc.connect(f'Driver={driver};SERVER={host_name};DATABASE={database_name};UID={user_name};PWD={user_password}')
    cursor = cnxn.cursor()
    return cursor

def get_data():
    cursor = mysql_connect()
    cursor.execute("SELECT id, policy_text FROM x_policy WHERE policy_text LIKE '%RITM%'")
    row = cursor.fetchone()
    while row:
        policy_id = row[0]
        policy_name = json.loads(row[1]).get('name')
        policy_text = json.loads(row[1])
        policy_users = policy_text.get('dataMaskPolicyItems')[0].get('users')
        for user in policy_users:
            end_time = json.loads(policy_text.get('options').get('POLICY_VALIDITY_SCHEDULES'))[0].get('endTime')
            expire_date = datetime.strptime(end_time, "%Y/%m/%d %H:%M:%S")
            delta_days = (expire_date - datetime.today()).days
            print(f'Policy Id: {policy_id}')
            print(f'Policy to {user}: {policy_name} will expire at {delta_days} days.')
        row = cursor.fetchone()
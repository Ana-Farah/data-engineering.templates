import boto3
import json
import pandas as pd

from datetime import datetime
from pytz import timezone
from trino.dbapi import connect
from trino.auth import BasicAuthentication

def get_secret(secret_name: str):
    client = boto3.client('secretsmanager')
    get_secret_value_response = client.get_secret_value(SecretId=secret_name)
    return get_secret_value_response['SecretString']
    
def get_glue_table_names(database_name: str):
    client = boto3.client('glue')
    response = client.get_tables(DatabaseName=database_name)
    table_names = []

    for table in response['TableList']:
        if 'latest' in table['Name']:
            table_names.append(table['Name'])

    return table_names

def get_trino_connection(secret_string: str):
    secret = json.loads(secret_string)
    return connect(
        host = secret['host'],
        port = secret['port'],
        user = secret['username'],
        catalog = secret['catalog'],
        schema = secret['schema'],
        auth=BasicAuthentication(secret['username'], secret['password']),
        http_scheme="https"
    )

def lambda_handler(event, context):
    secret_name = 'prod/engenhariadedados/trino/connection/key_value'
    catalog_name = 'trusted_integration'
    database_name = 'trusted_mixpanel'
    secret_string = get_secret(secret_name)
    engine = get_trino_connection(secret_string)
    connection = engine.cursor()

    glue_table_names = get_glue_table_names(database_name)
    
    for table in glue_table_names:
        print('Table: ', table)
        query_date = f"select json_query(meta,'lax $.dates') as step_label from {catalog_name}.{database_name}.{table}"
        rows = connection.execute(query_date).fetchall()
        date_list = json.loads(rows[0][0])
    
        for date in date_list:
            query = f"select json_query(data,'lax $.\"{date}\".steps') as step_label from {catalog_name}.{database_name}.{table}"
            rows = connection.execute(query).fetchall()
            result = json.loads(rows[0][0])
            print('Date: ', date)
            df = pd.DataFrame(result)
            #current_time = datetime.now(timezone('Brazil/East')).strftime('%H:%M:%S')
            df['date'] = f'{date}' #{current_time}
            columns_name = df.columns.tolist()
            data_types = ', '.join([f'{column} VARCHAR' for column in columns_name])
            connection.execute(f"""CREATE TABLE IF NOT EXISTS trusted.mixpanel.{table} ({data_types}) WITH (format='PARQUET', external_location = 's3a://datalake-neon-processed-prod/trusted/mixpanel/')""")
            data = df.to_dict('records')
            columns = ','.join(columns_name)
            for item in data:
                values = item.values()
                data_list = [f"{value}".replace('\'', '"') for value in values]
                connection.execute(f"""INSERT INTO trusted.mixpanel.{table} ({columns}) VALUES {tuple(data_list)}""")

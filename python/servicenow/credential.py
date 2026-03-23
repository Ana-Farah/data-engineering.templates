def get_secret(aws_access_key: str, aws_secret_access: str, environment: str):
    import boto3, json, config

    client = boto3.client(
        'secretsmanager',
        aws_access_key_id = aws_access_key,
        aws_secret_access_key = aws_secret_access,
        region_name = config.values[environment].get('region_name')
    )

    response = client.get_secret_value(SecretId = '{}/engenhariadedados/servicenow/credentials'.format(config.values[environment].get('env_name')))
    secret_dict = json.loads(response.get('SecretString'))
    return secret_dict
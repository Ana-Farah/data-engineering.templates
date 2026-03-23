import boto3, logging

def aws_login(region_name: str, profile_name: str):
    session = boto3.Session(profile_name=profile_name)
    client = session.client('appflow', region_name=region_name)
    return client

def describe_flow(appflow_name: str):
    client = aws_login('us-west-2', 'svc_de')
    response = client.describe_flow(flowName=appflow_name)
    return response

def create_flow():
    client = aws_login('us-west-2', 'svc_de')
    response = client.create_flow(
        flowName='mixpanel-engage-api-test',
        triggerConfig={'triggerType': 'OnDemand'},
        sourceFlowConfig={
            'connectorType': 'CustomConnector', 
            'apiVersion': '2.0', 
            'connectorProfileName': 'mixpanel_connection', 
            'sourceConnectorProperties': {
                'CustomConnector': {
                    'entityName': '/engage?project_id=2858656'
                }
            }
        },
        destinationFlowConfigList=[
            {
                'connectorType': 'S3', 
                'destinationConnectorProperties': {
                    'S3': {
                        'bucketName': 'data-platform-datalake-raw-hml',
                        'bucketPrefix': 'engage',
                        's3OutputFormatConfig': {
                            'fileType': 'PARQUET', 
                            'prefixConfig': {
                                'pathPrefixHierarchy': [
                                    'SCHEMA_VERSION', 
                                    'EXECUTION_ID'
                                ]
                            }, 
                            'aggregationConfig': {
                                'aggregationType': 'None'
                            }, 
                            'preserveSourceDataTyping': False
                        }
                    }
                }
            }
        ],
        metadataCatalogConfig={
            'glueDataCatalog': {
                'roleArn': 'arn:aws:iam::707388649197:role/APPFLOW_GLUE_CREATE_ROLE-HML', 
                'databaseName': 'mixpanel', 
                'tablePrefix': 'glue'
            }
        },
        tasks=[{'sourceFields': ['$distinct_id', '$properties'], 'connectorOperator': {'CustomConnector': 'PROJECTION'}, 'taskType': 'Filter', 'taskProperties': {}}, {'sourceFields': ['$distinct_id'], 'connectorOperator': {'CustomConnector': 'NO_OP'}, 'destinationField': '$distinct_id', 'taskType': 'Map', 'taskProperties': {'DESTINATION_DATA_TYPE': 'Integer', 'SOURCE_DATA_TYPE': 'Integer'}}, {'sourceFields': ['$properties'], 'connectorOperator': {'CustomConnector': 'NO_OP'}, 'destinationField': '$properties', 'taskType': 'Map', 'taskProperties': {'DESTINATION_DATA_TYPE': 'string', 'SOURCE_DATA_TYPE': 'Struct'}}]
    )
    print(response)


# appflow_name = 'mixpanel-engage-example'
# response = describe_flow(appflow_name)
# print(response)
create_flow()
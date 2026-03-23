import boto3
import os
import re
from datetime import datetime

def get_prefix_list(bucket: str):
     s3_client = boto3.client(
          's3',
          aws_access_key_id = os.getenv("AWS_ACCESS_KEY_ID"),
          aws_secret_access_key = os.getenv("AWS_SECRET_ACCESS_KEY")
     )

     paginator = s3_client.get_paginator('list_objects')
     prefix_list = [prefix.get('Prefix') for result in paginator.paginate(Bucket = bucket_name, Delimiter = '/') for prefix in result.get('CommonPrefixes') if prefix.get('Prefix') != 'checkpoints/']
     return prefix_list

def move_objects(prefix_list: list):
     s3 = boto3.resource('s3')
     bucket = s3.Bucket(bucket_name)
     pattern = r':?\/(([12][0-9]{3})(0[1-9]|1[012])(0[1-9]|[12][0-9]|3[01])([0,1][0-9]|2[0-3])([0-5][0-9]))+'

     for prefix in prefix_list:
          for item in bucket.objects.filter(Prefix = prefix):
               s3_key = item.key
               matches = re.findall(pattern, s3_key)
               s3_key_date = item.last_modified

               if item.storage_class == 'STANDARD':
                    if len(matches) > 0 and ('current_data' in s3_key) == False:
                         current_time = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
                         filename = 'logs/moved/s3_prd_objects.csv'
                         copy_source = {
                              'Bucket': bucket_name,
                              'Key': s3_key
                         }
                         obj = bucket.Object(s3_key)
                         obj.copy(copy_source, ExtraArgs = {
                              'StorageClass': 'DEEP_ARCHIVE', # change this value to choose another storage class
                              'MetadataDirective': 'COPY'
                         })
                         
                         with open(filename, 'a+') as file:
                              file.write('{},{},{},{},{}\n'.format(current_time, prefix.rstrip('/'), s3_key, item.size, s3_key_date))
                    else:
                         current_time = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
                         filename = 'logs/exceptions/s3_prd_exceptions.csv'.format(prefix.rstrip('/'))
                         with open(filename, 'a+') as logfile:
                              logfile.write('{},{},{},{},{}\n'.format(current_time, prefix.rstrip('/'), s3_key, item.size, s3_key_date))            

# Start of script
start_time = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
print('Datetime start script: {}'.format(start_time))

# Get all S3 prefixes
bucket_name = '<bucket_name>' # change this value
prefix_list = get_prefix_list(bucket = bucket_name)

# Move filtered S3 objects to another storage class
move_objects(prefix_list = prefix_list)

# End of script
end_time = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
print('Datetime end script: {}'.format(end_time))
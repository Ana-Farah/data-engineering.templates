import boto3
import csv

ACCESS_KEY = "xxx"
SECRET_KEY = "xxx"
region = 'us-west-2'

csv_file = 'all_access_points.csv'

# Create Boto3 clients for efs resource using the provided credentials
efs = boto3.client('efs', region_name=region, aws_access_key_id=ACCESS_KEY, aws_secret_access_key=SECRET_KEY)

with open(csv_file, 'r') as csv_file:
    reader = csv.reader(csv_file)
    access_points = [row[0] for row in reader]

for ap in access_points:
    efs.delete_access_point(
        AccessPointId=ap
    )
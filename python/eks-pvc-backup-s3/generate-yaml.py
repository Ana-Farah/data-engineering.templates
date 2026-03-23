import csv
import yaml
from jinja2 import Environment, FileSystemLoader

csv_file = 'user_names.csv'
yaml_template_file = 'backup-template.yaml'
output_file = 'restore-all-data.yaml'

loader = FileSystemLoader('.')
env = Environment(loader=loader)
template = env.get_template(yaml_template_file)

# Load the YAML template
with open(yaml_template_file, 'r') as template_file:
    yaml_template = yaml.safe_load(template_file)
    
# Read the CSV file and replace usernames in the YAML template
with open(csv_file, 'r') as csv_file:
    reader = csv.reader(csv_file)
    usernames = [row[0] for row in reader]
output_yaml = ''

for username in usernames:
    # Render the Jinja template with the username
    modified_yaml = template.render(username=username)
    # Concatenate the YAML outputs with "---" separator
    output_yaml += modified_yaml + '\n---\n'
    
# Write the modified YAML to the output file
with open(output_file, 'w') as output:
    output.write(output_yaml)
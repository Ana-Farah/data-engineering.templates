############[ CONFIGURACOES EC2 DEV ]###########

#-------------PROVIDER-------------
aws_region              = "us-east-1" # New Virginia

#------------- DATA-AMI -------------
ami_distro              = "amazon2"

#------------- SERVIDOR-CONFIG -------------
instance_type           = "t3.nano"
instance_count          = 1
instance_key_pair       = "data-platform-engineering-ec2-keypair-us-east-1"
iam_instance_profile    = "Role-IAC"
user_data_base64        = "./files/startup-prd.sh"
instance_monitoring     = true
disable_api_termination = false
volume_type             = "gp3"
volume_size             = 10
delete_on_termination   = true
encrypted               = true
iops                    = 3000
throughput              = 125
meta_http_endpoint      = "enabled"
meta_http_tokens        = "required"

#------------- NETWORK -------------
security_groups         = [
    "sg-09833af32157fcc2e" # SG-AWX
    ]
subnet_ids              = [
    "subnet-0f256338d91b7f066",     # sn-neon-data-engineering-app-dev-virginia-a
    "subnet-041ee4ea0a1c9e2a0"      # sn-neon-data-engineering-app-dev-virginia-c
    ]

#----------EC2 TAGS NOVO PADRAO----------
tag_billing                  = "tec_engenharia_dados"
tag_owner                    = "tec_data_platform"
tag_application              = "ec2"
tag_function                 = "ec2"
tag_environment              = "dev"
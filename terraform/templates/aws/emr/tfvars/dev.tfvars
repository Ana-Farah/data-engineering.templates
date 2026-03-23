############[ CONFIGURACOES DEV ]###########

#-------------PROVIDER-------------
aws_region              = "us-east-1" # New Virginia

#------------- EMR-CONFIG -------------
release_label           = "emr-6.5.0"
applications            = [
    "Hadoop", 
    "Hive", 
    "Pig", 
    "Spark",
    "Hue"
    ]
termination_protection        = false
autoscaling_role              = "EMR_AutoScaling_DefaultRole"
service_role                  = "EMR_DefaultRole_V2"

#------------- SERVIDOR-CONFIG -------------
master_instance_type          = "m6g.xlarge"
master_instance_count         = 1
core_instance_type            = "m6g.xlarge"
core_instance_count           = 1
key_name                      = "data-platform-engineering-ec2-keypair-us-east-1"
instance_profile              = "Role-IAC"
master_security_groups        = "sg-0f37898c2b4e2aab2"
slave_security_groups         = "sg-0f37898c2b4e2aab2"
master_ebs_size               = 100
master_ebs_type               = "gp2"
core_ebs_size                 = 100
core_ebs_type                 = "gp2"
subnet_id                     = "subnet-0a31d8d90a2f6a976"     #sn-neon-data-engineering-app-dev-virginia-a

Name                          = "cluster-emr-teste"
tag_billing                   = "tec_engenharia_dados"
tag_owner                     = "tec_engenharia_dados"
tag_application               = "emr"
tag_function                  = "cluster-teste"
tag_environment               = "dev"
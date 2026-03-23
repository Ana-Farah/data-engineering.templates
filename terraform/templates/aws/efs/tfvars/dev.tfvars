########################################
#--------------- PROVIDER --------------
########################################
aws_region = "us-east-1" # virginia

#-------PROFILES PARA TESTES LOCAIS-----
aws_profile_orig = "discovery"
aws_profile_dest = "terraform-prdleg"

############################################
#------------------  TAGS ------------------
############################################
tag_application = "airflow"
tag_billing     = "tec_engenharia_dados"
tag_environment = "dev"
tag_function    = "gitsync"
tag_owner       = "tec_data_platform"

############################################
#------------------ REDES ------------------
############################################
security_group_name_application  = "airflow"
subnet_a                         = "sn-neon-data-engineering-k8s-dev-virginia-a"
subnet_c                         = "sn-neon-data-engineering-k8s-dev-virginia-c"
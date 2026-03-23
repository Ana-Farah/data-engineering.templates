######[ CONFIGURACOES SECRET MANAGER ]######

#-------------PROVIDER-------------
aws_region              = "us-west-2" #Oregon

#------------ SECRET MANAGER -------------

secret_name  = "hml/growthbook/trino"
description  = "Service account used into Growthbook application to Trino datasource"
user_name    = "svc_growthbook"
trino_host   = "trino-pipeline.dehml.in.devneon.com.br:443"
catalog      = "hive"
source       = "growthbook"
client_tags  = "app"
protocol     = "https"

#---------- TAGS OBRIGATÓRIAS ------------
tag_application              = "transformation_engine"
tag_billing                  = "tec_engenharia_dados"
tag_environment              = "hml"
tag_function                 = "secret_manager"
tag_owner                    = "tec_engenharia_dados"
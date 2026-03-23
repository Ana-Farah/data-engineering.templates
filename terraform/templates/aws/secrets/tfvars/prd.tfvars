######[ CONFIGURACOES SECRET MANAGER ]######

#-------------PROVIDER-------------
aws_region              = "sa-east-1" #SP

#------------ SECRET MANAGER -------------

secret_name  = "growthbook/trino"
description  = "Service account used into Growthbook application to Trino datasource"
user_name    = "svc_growthbook"
trino_host   = "trino-pipeline.de.in.devneon.com.br:443"
catalog      = "hive"
source_name  = "growthbook"
client_tags  = "app"
protocol     = "https"

#---------- TAGS OBRIGATÓRIAS ------------
tag_application              = "growthbook"
tag_billing                  = "tec_engenharia_dados"
tag_environment              = "prd"
tag_function                 = "secret_manager"
tag_owner                    = "tec_engenharia_dados"
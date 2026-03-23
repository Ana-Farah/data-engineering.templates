######[ CONFIGURACOES SECRET MANAGER ]######

#-------------PROVIDER-------------
aws_region              = "sa-east-1" #SP

#------------ SECRET MANAGER -------------

secret_name  = "engenhariadedados/superset/ldap"
description  = "Service account used into Superset application to ldap requests"
ldap_server  = "ldap://neon.local:389"
ldap_bind_user = "CN=Svc Superset,OU=Servicos,OU=Users,OU=Sites,DC=neon,DC=local"

#---------- TAGS OBRIGATÓRIAS ------------
tag_application              = "superset"
tag_billing                  = "tec_engenharia_dados"
tag_environment              = "prd"
tag_function                 = "service_account"
tag_owner                    = "tec_engenharia_dados"
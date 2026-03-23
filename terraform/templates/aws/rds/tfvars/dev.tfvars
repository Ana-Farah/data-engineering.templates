############[ CONFIGURACOES RDS ]###########

#-------------PROVIDER-------------
aws_region              = "us-east-1" # New Virginia

#----------RDS-AUTH----------
db_user                 = "engenharia_dados"

#----------RDS-CONFIG----------
allocated_storage       = "20"
max_allocated_storage   = "100"
storage_type            = "gp2"
storage_encrypted       = true
engine                  = "mysql"
engine_version          = "8.0.28"
instance_class          = "db.t3.micro"
multi_az                = false
rds_name                = "postgrestest"
identifier              = "postgres-dev"
parameter_group         = ""
skip_final_snapshot     = true
backup_retention_period = 7
backup_window           = "08:51-09:21"
maintenance_window      = "Tue:13:03-Tue:13:33"
enabled_cloudwatch_logs_exports = ["audit", "error", "general", "slowquery"]

#----------RDS-NETWORK----------
subnet_group_name       = "default-vpc-0e7115e5c4926b25b"
vpc_security_group_ids  = ["sg-0f37898c2b4e2aab2"] #SG-temp-migration-tests

#------------ SECRET MANAGER -------------

secret_name = "dev/engenhariadedados/mysql/datahub"
description = "Secret value from main user to MySQL"

#---------- TAGS OBRIGATÓRIAS ------------
tag_billing                  = "tec_engenharia_dados"
tag_owner                    = "tec_engenharia_dados"
tag_application              = "datahub"
tag_function                 = "mysql"
tag_environment              = "dev"
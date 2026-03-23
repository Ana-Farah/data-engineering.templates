############[ CONFIGURACOES DEV ]###########

#-------------PROVIDER-------------
aws_region                  = "us-east-1" # New Virginia

#------------S3 CONFIG------------
sse_algorithm               = "AES256"
acl                         = "private"

#-------------S3 RULE-------------
block_public_acls           = true
block_public_policy         = true
ignore_public_acls          = true
restrict_public_buckets     = true

#------------- S3 TAGS-------------
tag_application             = "datalake"
tag_billing                 = "tec_engenharia_dados"
tag_environment             = "dev"
tag_function                = "consumer"
tag_owner                   = "tec_engenharia_dados"
tag_resourcetype            = "s3"
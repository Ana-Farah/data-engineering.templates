############[ CONFIGURACOES DEV ]###########
#-------------PROVIDER-------------
aws_region                  = "us-east-1" # N. Virginia

#-------------LAMBDA-------------
lambda_name                 = "kill_trino_query"
lambda_role                 = "arn:aws:iam::643763493128:role/Lambda_DevRole"
lambda_handler              = "kill_trino_query.lambda_handler"
lambda_filename             = "./files/killtrinoqueries.zip"
lambda_runtime              = "python3.7"
lambda_memory_size          = 512
lambda_timeout              = 270


#------------- LAMBDA TAGS -------------
tag_application             = "lambda"
tag_billing                 = "tec_engenharia_dados"
tag_environment             = "dev"
tag_function                = "lambda"
tag_owner                   = "tec_engenharia_dados"

#-------- CLOUDWATCH LOG GROUP --------
group_log_name              = "/aws/lambda/"
retention_in_days           = 7

#------------- EVENT RULE -------------
event_name                  = "devteste"
description                 = "Trigger to execute lambda_devteste"
schedule_expression         = "rate(15 minutes)"

#------------- LAMBDA PERMISSION -------------
statement_id                = "AllowExecutionFromCloud"
action                      = "lambda:InvokeFunction"
principal                   = "lambda.amazonaws.com"
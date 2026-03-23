# -- Variaveis de configuracao dos recursos contruidos

# SINTAXE: variable <UNIQUE_VAR_NAME>

#-------------PROVIDER-------------
variable "aws_region" {
  description = "Define a região onde o recurso será provisionado"
  type        = string
}

#-------------LAMBDA-------------
variable "lambda_name" {
  description = "Nome da função Lambda (OBRIGATÓRIO)"
  type        = string
}
variable "lambda_role" {
  description = "ARN da role para execução das tarefas (OBRIGATÓRIO)"
  type        = string
}
variable "lambda_handler" {
  description = "Entrypoint da função Lambda."
  type        = string
}
variable "lambda_filename" {
  description = "Caminho e nome do arquivo com o script do Lambda."
  type        = string
}
variable "lambda_runtime" {
  description = "Runtime da função Lambda"
  type        = string
  default     = "python3.6" # python2.7 | python3.6 | python3.7 | python3.8 | python3.9
}
variable "lambda_memory_size" {
  description = "Tempo limite para a execução da função Lambda"
  type        = number
  default     = 128  
}
variable "lambda_timeout" {
  description = "Tempo limite para a execução da função Lambda"
  type        = number
  default     = 3
}
variable "lambda_env_vars" {
  description = "Mapa de variáveis de ambiente acessiveis à função durante execução"
  type        = map(string)
  default = {
    "chave" = "valor"
  }
}

#------------- LAMBDA TAGS-------------
# variable "tag_account" {
#   description = "Conta onde o recurso se encontra"
#   type        = string
# }
variable "tag_application" {
  description = "Informa a tecnologia contida no recurso"
  type        = string
}
variable "tag_billing" {
  description = "Informa o responsável pelo custo do recurso"
  type        = string
}
# variable "tag_bu" {
#   description = "Business Unit"
#   type        = string
# }
# variable "tag_cloud" {
#   description = "Informa a provedora cloud"
#   type        = string
# }
variable "tag_environment" {
  description = "Ambiente onde o recurso se encontra"
  type        = string
}
variable "tag_function" {
  description = "Define o objetivo e uso do recurso"
  type        = string
}
# variable "tag_organization" {
#   description = ""
#   type        = string
# }
variable "tag_owner" {
  # "InfraCloud", "Engenharia de TI", "Engenharia de Dados", "SegInfo", "Telecom"
  description = "Informa o time responsavel pela administracao e suporte"
  type        = string
}
# variable "tag_repo" {
#   description = "Repositorio do código de provisionamento"
#   type        = string
# }

#-------- CLOUDWATCH LOG GROUP --------
variable "group_log_name" {
  description = "Nome do group log da lambda."
  type        = string
}
variable "retention_in_days" {
  description = "Tempo máximo de retenção"
  type        = number
}

#------------- EVENT RULE -------------
variable "event_name" {
  description = "Nome da regra no EventBridge"
  type        = string
}
variable "description" {
  description = "Descrição da regra no EventBridge"
  type        = string
}
variable "schedule_expression" {
  description = "Tipo da regra agendada no EventBridge. Pode ser cron ou rate."
  type        = string
}

#------------- LAMBDA PERMISSION -------------
variable "statement_id" {
  description = "ID do estado para execução da lambda"
  type        = string
}
variable "action" {
  description = "Ação realizada na lambda"
  type        = string
}
variable "principal" {
  description = "Recurso que está solicitando permissão."
  type        = string
}
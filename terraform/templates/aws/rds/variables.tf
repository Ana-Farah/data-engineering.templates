# -- Variaveis de configuracao dos recursos contruidos

# SINTAXE: variable <UNIQUE_VAR_NAME>

#-------------PROVIDER-------------
variable "aws_region" {
    description = "Variavel para definição da regiao AWS, pode variar conforme conta selecionada."
    type = string
    default = "us-east-1" # New Virginia
}

#----------RDS-AUTH----------
variable "db_user" {
    description = "Define o usuário de autenticação do RDS"
    sensitive = true
}

#----------RDS-CONFIG----------
variable "allocated_storage" {
    description = "Valor de espaço disponível"
}
variable "max_allocated_storage" {
    description = "Valor máximo de espaço disponível"
}
variable "storage_type" {
    description = "Tipo do disco"
    type        = string
}
variable "storage_encrypted" {
    description = "Criptografia do disco"
    type        = bool
}
variable "engine" {
    description = "Engine do banco de dados"
    type        = string
}
variable "engine_version" {
    description = "Versão da engine"
    type        = string
}
variable "instance_class" {
    description = "Tipo de instância utilizado"
    type        = string 
}
variable "multi_az" {
    description = "Especifica se a instância RDS é multi-AZ"
    type        = bool
}
variable "rds_name" {
    description = "Nome do banco de dados"
    type        = string
}
variable "identifier" {
    description = "Nome do RDS"
    type        = string
}
variable "parameter_group" {
    description = "Nome do grupo de parâmetro"
}
variable "skip_final_snapshot" {
  type = bool
  default = true
}
variable "backup_retention_period" {
  description = "Quantidade de dias para retenção de backups"
}
variable "backup_window" {
  description = "Intervalo diário para a criação dos backups automatizados"
}
variable "maintenance_window" {
  description = "Intervalo para a manutenção dos backups automatizados"
}
variable "enabled_cloudwatch_logs_exports" {
  description = "Lista dos grupos de logs exportados para o Cloudwatch"
}
#----------RDS-NETWORK----------
variable "subnet_group_name" {
  description = "Nome do grupo de subnet"
  type        = string
}
variable "vpc_security_group_ids" {
    description = "Lista dos grupos de segurança da VPC"
}
#------------ SECRET MANAGER -------------
variable "secret_name" {
  description = "Nome do segredo"
}
variable "description" {
  description = "Descrição da finalidade do segredo"
}
#----------RDS TAGS OBRIGATÓRIAS----------
variable "tag_billing" {
  # Valores: cloud, seginfo, engenharia-dados, engenharia-ti, telecom
  description = "Informa o responsável pelo custo do recurso"
  type = string
}
variable "tag_owner" {
  # Valores: cloud, seginfo, engenharia-dados, engenharia-ti, telecom
  description = "Informa o time responsavel pela administracao e suporte"
  type        = string
}
variable "tag_application" {
  description = "Informa a tecnologia contida no recurso"
  type        = string
}
variable "tag_function" {
  description = "Define o objetivo e uso do recurso"
  type        = string
}
variable "tag_environment" {
  description = "Ambiente onde o recurso se encontra"
  type        = string
}
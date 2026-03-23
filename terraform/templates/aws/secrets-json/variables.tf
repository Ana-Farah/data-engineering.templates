# -- Variaveis de configuracao dos recursos contruidos

# SINTAXE: variable <UNIQUE_VAR_NAME>

#-------------PROVIDER-------------
variable "aws_region" {
    description = "Variavel para definição da regiao AWS, pode variar conforme conta selecionada."
    type = string
    default = "us-west-2" # Oregon
}
#------------ SECRET MANAGER -------------
variable "secret_name" {
  description = "Nome do segredo"
}
variable "description" {
  description = "Descrição da finalidade do segredo"
}
variable "ldap_server" {
  description = "Endereço do servidor LDAP"
}
variable "ldap_bind_user" {
  description = "Usuário de bind do LDAP"
}

#----------RDS TAGS OBRIGATÓRIAS----------
variable "tag_application" {
  description = "Informa a tecnologia contida no recurso"
  type        = string
}
variable "tag_billing" {
  # Valores: cloud, seginfo, engenharia-dados, engenharia-ti, telecom
  description = "Informa o responsável pelo custo do recurso"
  type = string
}
variable "tag_environment" {
  description = "Ambiente onde o recurso se encontra"
  type        = string
}
variable "tag_function" {
  description = "Define o objetivo e uso do recurso"
  type        = string
}
variable "tag_owner" {
  # Valores: cloud, seginfo, engenharia-dados, engenharia-ti, telecom
  description = "Informa o time responsavel pela administracao e suporte"
  type        = string
}
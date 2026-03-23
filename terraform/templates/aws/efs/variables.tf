########################################
#--------------- PROVIDER --------------
########################################
variable "aws_region" {
  description                  = "Define a região onde o recurso será provisionado"
  type                         = string
  default                      = "us-east-1" # Oregon
}


#--------PROFILES PARA TESTES LOCAIS--------
variable "aws_profile_orig" {
  description                  = "AWS CLI profile with credentials"
  type                         = string
}
variable "aws_profile_dest" {
  description                  = "AWS CLI profile with credentials"
  type                         = string
}


############################################
#------------------- TAGS ------------------
############################################
variable "tag_application" {
  description                  = "Informa a tecnologia contida no recurso"
  type                         = string
}
variable "tag_billing" {
  description                  = "Informa o responsável pelo custo do recurso"
  type                         = string
}
variable "tag_environment" {
  description                  = "Ambiente onde o recurso se encontra"
  type                         = string
}
variable "tag_function" {
  description                  = "Define o objetivo e uso do recurso"
  type                         = string
}
variable "tag_owner" {
  # "InfraCloud", "Engenharia de TI", "Engenharia de Dados", "SegInfo", "Telecom"
  description                  = "Informa o time responsavel pela administracao e suporte"
  type                         = string
}
variable "tag_owner_name" {
  description                  = "Define o padrão para o nome owner"
  type                         = map(string)
  default = {
    "tec_engenharia_dados"     = "data-platform",
    "tec_data_platform"        = "data-platform",
    "tec_data_mlops"           = "data-mlops",
    "tec_data_processing"      = "data-processing",
    "tec_data_viz"             = "data-viz"
  }
}

############################################
#------------------ REDES ------------------
############################################
variable "security_group_name_application" {
  description                  = "Nome da aplicação usada pela Security Group"
  type                         = string
}
variable "subnet_a" {
  description                  = "Nome da subnet a"
  type                         = string
}
variable "subnet_c" {
  description                  = "Nome da subnet c"
  type                         = string
}
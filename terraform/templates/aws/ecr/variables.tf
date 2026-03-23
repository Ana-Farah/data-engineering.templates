########################################
#--------------- PROVIDER --------------
########################################

variable "aws_region" {
  description = "Define a região onde o recurso será provisionado"
  type        = string
}
variable "image_tag_mutability" {
  description = "Configuração para mutabilidade da tag do repositório"
  type        = string
}
variable "encryption_type" {
  description = "Tipo da criptografia utilizada no repositório"
  type        = string
}
variable "scan_on_push" {
  description = "Informa se a imagem será analisada após o push dela para o repositório"
  type        = string
}
variable "external_docker_image" {
  description = "Informa o nome da imagem externa"
  type        = string
}
variable "external_docker_image_version" {
  description = "Informa a versão da imagem externa"
  type        = string
}
variable "internal_docker_image_version" {
  description = "Informa a versão da imagem já internalizada"
  type        = string
}
############################################
#------------- MANDATORY TAGS --------------
############################################
variable "tag_application" {
  description = "Informa a tecnologia contida no recurso"
  type        = string
}
variable "tag_billing" {
  description = "Informa o responsável pelo custo do recurso"
  type        = string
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
  description = "Informa o time responsavel pela administracao e suporte"
  type        = string
}
variable "tag_source" {
  description = "Informa a origem da imagem docker"
  type        = string
}
variable "tag_customized" {
  description = "Informa se a imagem foi alterada."
  type        = string
}
variable "tag_owner_name" {
  description = "Define o padrão para o nome owner"
  type        = map(string)
  default = {
    "tec_data_platform"        = "data-platform",
    "tec_data_mlops"           = "data-mlops",
    "tec_data_processing"      = "data-processing",
    "tec_data_viz"             = "data-viz"
  }
}
variable "tag_internal" {
  description = "Define o padrão para o nome owner"
  type        = map(string)
  default = {
    "yes"                      = "-internal",
    "no"                       = ""
  }
}
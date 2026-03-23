# -- Variaveis de configuracao dos recursos contruidos

########################################
#--------------- PROVIDER --------------
########################################
variable "aws_region" {
  description = "Define a região onde o recurso será provisionado"
  type        = string
}

########################################
#---------------S3 CONFIG---------------
########################################
variable "sse_algorithm" {
  # Options: "AES256", "aws:kms"
  description = "Tipo de Criptografia para o bucket"
  type        = string
}
variable "acl" {
  # Options: "private"
  description = "Configuration block that sets the ACL permissions for an object per grantee"
  type        = string
}

########################################
#----------------S3 RULE----------------
########################################
variable "block_public_acls" {
  description = "Block public access to buckets and objects granted through new access control lists (ACLs)"
  type        = bool
  default     = true
}
variable "block_public_policy" {
  description = "Block public access to buckets and objects granted through new public bucket or access point policies"
  type        = bool
  default     = true
}
variable "ignore_public_acls" {
  description = "Block public access to buckets and objects granted through any access control lists (ACLs)"
  type        = bool
  default     = true
}
variable "restrict_public_buckets" {
  description = "Block public and cross-account access to buckets and objects through any public bucket or access point policies"
  type        = bool
  default     = true
}

############################################
#------------------S3 TAGS -----------------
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
  # "InfraCloud", "Engenharia de TI", "Engenharia de Dados", "SegInfo", "Telecom"
  description = "Informa o time responsavel pela administracao e suporte"
  type        = string
}
variable "tag_resourcetype" {
  description = "Tipo de recurso"
  type        = string
}
variable "tag_owner_name" {
  description = "Define o padrão para o nome owner"
  type        = map(string)
  default = {
    "tec_engenharia_dados"     = "data-platform",
    "tec_data_mlops"           = "data-mlops",
    "tec_data_processing"      = "data-processing",
    "tec_data_viz"             = "data-viz"
  }
}
# -- Variaveis de configuracao dos recursos contruidos

# SINTAXE: variable <UNIQUE_VAR_NAME>

#-------------PROVIDER-------------
variable "aws_region" {
  description = "Define a região onde o recurso será provisionado"
  type        = string
}
#------------- EMR-CONFIG -------------
variable "release_label" {
  description = "Define a versão de lançamento do AWS EMR"
  type = string
}
variable "applications" {
  description = "Lista de aplicações para o cluster"
  type        = list(string)
}
variable "termination_protection" {
  description = "Define a versão de lançamento do AWS EMR"
  type = string
}
variable "service_role" {
  description = "Define a role padrão para o AWS EMR"
  type = string
}
#------------- SERVIDOR-CONFIG -------------
variable "key_name" {
  description = "Chave utilizada para criar a instância"
  type        = string
}
variable "subnet_id" {
  description = "Subnet da VPC selecionada"
  type        = string
}
variable "master_instance_type" {
  description = "Tipo de instância do nó master"
  type        = string
}
variable "master_instance_count" {
  description = "Numero de instâncias criadas (master)"
  type        = number
}
variable "core_instance_type" {
  description = "Tipo de instância do nó core"
  type        = string
}
variable "core_instance_count" {
  description = "Numero de instâncias criadas (core)"
  type        = number
}
variable "instance_profile" {
  description = "Role padrão anexada à instância"
  type        = string
}
# variable "emr_master_security_group" {
#   description = "Security group principal do nó master"
#   type        = string
# }
# variable "emr_slave_security_group" {
#   description = "Security group principal do nó core"
#   type        = string
# }
variable "master_security_groups" {
  description = "Lista de security groups do nó master"
  type        = string
}
variable "slave_security_groups" {
  description = "Lista de security groups dos nós core"
  type        = string
}
# variable "service_access_security_group" {
#   description = "Lista de security groups da acesso da conta de serviço"
#   type        = string
# }
variable "master_ebs_size" {
  description = "Tamanho do disco do nó master"
  type        = number
}
variable "master_ebs_type" {
  description = "Tipo do disco do nó master"
  type        = string
}
variable "core_ebs_size" {
  description = "Tamanho do disco do nó core"
  type        = number
}
variable "core_ebs_type" {
  description = "Tipo do disco do nó core"
  type        = string
}

#----------EC2 TAGS OBRIGATÓRIAS----------
variable "Name" {
  # Max 15 caracteres
  description = "Nome da instância"
  type        = string
}

#----------EC2 TAGS NOVO PADRÃO----------
variable "tag_billing" {
  description = "Informa o responsável pelo custo do recurso"
  type = string
}
variable "tag_owner" {
  # "InfraCloud", "Engenharia de TI", "Engenharia de Dados", "SegInfo", "Telecom"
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
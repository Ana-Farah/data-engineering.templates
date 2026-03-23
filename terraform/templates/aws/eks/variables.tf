########################################
#--------------- PROVIDER --------------
########################################

variable "aws_region" {
  description = "Define a região onde o recurso será provisionado"
  type        = string
}

#------------- PROVIDER ---------------------
variable "cluster_name" {
  description = "Define o nome do cluster que será provisionado"
  type        = string
}
variable "role_arn" {
  description = "ARN da função para "
}
#------------- WORKNODES-CONFIG -------------
variable "node_name" {
  description = "Define o nome dos nós do cluster"
  type        = string
}
variable "worknodes" {
  description = "Quantidade de nós que nascerá com o cluster"
  type        = string
}
variable "worknode_desired_size" {
  description = "Quantidade desejada de nós"
  type        = string
}
variable "worknode_max_size" {
  description = "Quantidade maxima de nós que o cluster poderá ter"
  type        = string
}
variable "worknode_min_size" {
  description = "Quantidade minima de nós que o cluster deverá ter"
  type        = string
}

#------------- CLUSTER-CONFIG -------------
variable "subnet_ids" {
  description = "lista de Subnets"
  type        = list(string)
}
variable "security_group_ids" {
  description = "lista de Subnets"
  type        = list(string)
} 
variable "keypair" {
  description = "keypair worker nodes"
  type        = string
}
############################################
#------------- MANDATORY TAGS --------------
############################################

variable "tag_application" {
  description = "Informa a tecnologia contida no recurso"
  type        = string
}
variable "tag_function" {
  description = "Define o objetivo e uso do recurso"
  type        = string
}
variable "tag_name" {
  description = "Informa o nome do recurso"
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
variable "tag_owner" {
  # "InfraCloud", "Engenharia de TI", "Engenharia de Dados", "SegInfo", "Telecom"
  description = "Informa o time responsavel pela administracao e suporte"
  type        = string
}

variable "addon_vpc_cni_name" {
  description = "Nome do complemento para vpc cni"
  type        = string
}
variable "addon_vpc_cni_version" {
  description = "Informa a versao do complemento vpc cni"
  type        = string
}
variable "addon_core_dns_name" {
  description = "Nome do complemento para coredns"
  type        = string
}
variable "addon_core_dns_version" {
  description = "Informa a versao do complemento do coredns"
  type        = string
}
variable "addon_kube_proxy_name" {
  description = "Nome do complemento para kube-proxy"
  type        = string
}
variable "addon_kube_proxy_version" {
  description = "Informa a versao do complemento do kube-proxy"
  type        = string
}
variable "domain_name" {
  description = "Dominio validado do certificado ACM"
  type        = string
}
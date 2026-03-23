# -- Variaveis de configuracao dos recursos contruidos

# SINTAXE: variable <UNIQUE_VAR_NAME>

########################################
#--------------- PROVIDER --------------
########################################
variable "aws_region" {
  description = "Define a região onde o recurso será provisionado"
  type        = string
}

########################################
#---------- AMI FORA DA LISTA-----------
#
# ANTES DE USAR DELETE O ARQUIVO DATA
# E COMENTE O BLOCO DE DATA-AMI ABAIXO
#
########################################

# variable "ami_id" {
#   description = "Seleciona AMI na lista 'name_ami'"
# }

########################################
#--------------- DATA-AMI --------------
########################################

#------------ AMI DA LISTA--------------
variable "ami_distro" {
  description = "Seleciona AMI na lista 'name_ami'"
}

#------ NAO ALTERE O BLOCO ABAIXO ------

variable "ami_owners" {
  description = "Define o owner da AMI"
  type        = map(string)
  default = {
    "amazon2"    = "amazon",
    "win12sql16" = "amazon",
    "win16"      = "amazon",
    "win16sql17" = "amazon",
    "win16sql19" = "amazon",
    "win19"      = "amazon",
    "win19sql17" = "amazon",
    "win19sql19" = "amazon",
    "rhel8"      = "309956199498",
    "ubuntu18"   = "099720109477",
    "ubuntu20"   = "099720109477"
  }
}

variable "ami_name" {
  description = "Define a AMI"
  type        = map(string)
  default = {
    "amazon2"    = "amzn2-ami-hvm-2.*",
    "win12sql16" = "Windows_Server-2012-R2_RTM-English-64Bit-SQL_2016_SP3_Enterprise-*",
    "win16"      = "Windows_Server-2016-English-Full-Base-*",
    "win16sql17" = "Windows_Server-2016-English-*-SQL_2017_Enterprise-*",
    "win16sql19" = "Windows_Server-2016-English-*-SQL_2019_Enterprise-*",
    "win19"      = "Windows_Server-2019-English-Full-Base-*",
    "win19sql17" = "Windows_Server-2019-English-*-SQL_2017_Enterprise-*",
    "win19sql19" = "Windows_Server-2019-English-*-SQL_2019_Enterprise-*",
    "rhel8"      = "RHEL_HA-8.*_HVM-*-x86_64*",
    "ubuntu18"   = "ubuntu/images/hvm-ssd/ubuntu-bionic-18.*-amd64-server-*",
    "ubuntu20"   = "ubuntu/images/hvm-ssd/ubuntu-focal-20.*-amd64-server-*"
  }
}

############################################
#------------- SERVIDOR-CONFIG -------------
############################################

variable "instance_count" {
  description = "Numero de instância criada"
  type        = number
}
variable "instance_type" {
  description = "Tipo de instancia"
  type        = string
}
variable "instance_key_pair" {
  description = "Chave utilizada para criar a instância"
  type        = string
}
variable "iam_instance_profile" {
  description = "Role padrão anexada à instância. Usar padrão Role-IAC; exceto Lab."
  type        = string
  default     = "Role-IAC"
}
variable "user_data_base64" {
  description = "Path para execução do startup script"
}
variable "instance_monitoring" {
  description = "Monitoração do CloudWatch"
  type        = bool
  default     = true # ativo
}
variable "disable_api_termination" {
  description = "Proteção de encerramento de instância via comando"
  type        = bool
  default     = false # desativado
}
variable "meta_http_endpoint" {
  # IMDSv1: enabled, disabled
  description = "Define se o serviço de metadata está disponível"
  type        = string
  default     = "disabled"
}
variable "meta_http_tokens" {
  # IMDSv2: optional, required
  description = "Define se o serviço de metadata requer session tokens"
  type        = string
  default     = "required"
}

############################################
#------------ ROOT DEVICE VOLUME -----------
############################################
variable "delete_on_termination" {
  description = "Determina se o disco será excluido ou não ao termino da instancia"
  type        = bool
  default     = true # ativo
}
variable "encrypted" {
  description = "Determina se o disco será criptografado"
  type        = bool
  default     = true # ativo
}
variable "volume_size" {
  #windows = 80, Linux = 20
  description = "Determina o tamanho do volume em gibibytes(GiB)"
  type        = number
}
variable "volume_type" {
  description = "Determina o tipo do volume"
  type        = string
}
variable "iops" {
  description = "Determina o número de iops"
  type        = number
}
variable "throughput" {
  description = "Determina o throughput"
  type        = number
}

############################################
#----------------- NETWORK -----------------
############################################
variable "security_groups" {
  description = "Lista de security groups"
  type        = list(string)
}
variable "subnet_ids" {
  description = "Lista de subnets"
  type        = list(string)
  default     = ["sg-0fb22356e77afdb4e"] # SG-AWX
}

############################################
#-----------EC2 TAGS OBRIGATÓRIAS-----------
############################################

variable "tag_billing" {
  # "cloud", "seginfo", "engenharia-dados", "engenharia-ti", "telecom"
  description = "Informa o responsável pelo custo do recurso"
  type        = string
}
variable "tag_owner" {
  # "cloud", "seginfo", "engenharia-dados", "engenharia-ti", "telecom"
  description = "Informa o time responsavel pela administracao e suporte"
  type        = string
}
variable "tag_application" {
  # não vazio
  description = "Informa a tecnologia contida no recurso"
  type        = string
}
variable "tag_function" {
  # não vazio
  description = "Define o objetivo e uso do recurso"
  type        = string
}
variable "tag_environment" {
  # "prd", "dev", "hml", "svc", "lab"
  description = "Ambiente onde o recurso se encontra"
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
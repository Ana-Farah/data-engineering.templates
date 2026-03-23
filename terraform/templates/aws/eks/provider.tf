# -- Define o cloud provider onde os recursos serao construidos
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~>3.66.0"
    }
     kubernetes = {
      source = "hashicorp/kubernetes"
      version = "2.11.0"
    }
    
  }
}

provider "kubernetes" {
  config_path    = "~/.kube/config"
  config_context = "my-context"
}

# SINTAXE: provider <CLOUD-PROVIDER>
provider "aws" {
  region = var.aws_region # regiao onde os recursos serao construidos

  #-----------------------------------------------------
  # Descomentar para testes locais
  #-----------------------------------------------------
  #shared_credentials_file = "%USERPROFILE%/\\.aws/credentials"
  #profile                 = "coredev"
}
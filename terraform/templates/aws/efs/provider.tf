# -- Define o cloud provider onde os recursos serao construidos
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~>4.67.0"
    }
  }
}

# SINTAXE: provider <CLOUD-PROVIDER>
provider "aws" {
  region = var.aws_region # regiao onde os recursos serao construidos
  profile = var.aws_profile_orig
  #-----------------------------------------------------
  # Descomentar para testes locais
  #-----------------------------------------------------
  # shared_credentials_file = "%USERPROFILE%/\\.aws/credentials"
  # profile                 = "terraform-lab"

  default_tags {
    tags = {
      billing      = var.tag_billing
      environment  = var.tag_environment
      owner        = var.tag_owner
      application  = var.tag_application
      function     = var.tag_function
    }
  }
}
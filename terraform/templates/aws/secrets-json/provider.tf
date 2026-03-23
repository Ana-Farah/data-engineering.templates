# -- Define o cloud provider onde os recursos serao construidos
terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
      version = "3.54.0"
    }
  }
}

# SINTAXE: provider <CLOUD-PROVIDER>
provider "aws" {
  region = var.aws_region # regiao onde os recursos serao construidos
  profile = "eng"
}
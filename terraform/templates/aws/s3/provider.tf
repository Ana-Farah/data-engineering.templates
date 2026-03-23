# -- Define o cloud provider onde os recursos serao construidos
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~>3.66.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}
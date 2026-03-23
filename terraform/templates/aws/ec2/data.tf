###############################################################
#---------------------QUERY DE DADOS PARA----------------------
#------------------PREENCHIMENTO AUTOMATICO--------------------
###############################################################

# SINTAXE: data <TYPE> <UNIQUE_NAME>

data "aws_ami" "aws_neon_ami" {
  most_recent = true
  owners      = [lookup(var.ami_owners, var.ami_distro)]

  filter {
    name   = "name"
    values = [lookup(var.ami_name, var.ami_distro)]
  }

  filter {
    name   = "architecture"
    values = ["x86_64"]
  }

  filter {
    name   = "root-device-type"
    values = ["ebs"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}
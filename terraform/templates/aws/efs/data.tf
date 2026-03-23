
data "aws_subnets" "subnet_c" {
  filter {
    name   = "tag:Name"
    values = ["${var.subnet_c}"] 
  }
}

data "aws_subnets" "subnet_a" {
  filter {
    name   = "tag:Name"
    values = ["${var.subnet_a}"] 
  }
}

data "aws_security_groups" "airflow" {
  filter {
    name   = "group-name"
    values = ["*${var.security_group_name_application}*"]
  }
}
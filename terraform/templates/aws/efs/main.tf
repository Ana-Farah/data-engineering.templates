resource "aws_efs_file_system" "efs-airflow" {
  #creation_token                    = "${lookup(var.tag_owner_name, var.tag_owner)}-${var.tag_application}-${var.tag_function}"
  throughput_mode                   = "provisioned"
  provisioned_throughput_in_mibps   = "5"
  encrypted                         = true
  tags                  = {
    Name                = "${lookup(var.tag_owner_name, var.tag_owner)}-${var.tag_application}-${var.tag_function}"
    application         = var.tag_application
    billing             = var.tag_billing
    environment         = var.tag_environment
    function            = var.tag_function
    owner               = var.tag_owner
  }

}

resource "aws_efs_mount_target" "efs-mount-a" {
  file_system_id                    = aws_efs_file_system.efs-airflow.id
  subnet_id                         = flatten(data.aws_subnets.subnet_a.ids)[0]
  security_groups                   = data.aws_security_groups.airflow.ids #[var.security_group]
}

resource "aws_efs_mount_target" "efs-mount-c" {
  file_system_id                    = aws_efs_file_system.efs-airflow.id
  subnet_id                         = flatten(data.aws_subnets.subnet_c.ids)[0]
  security_groups                   = data.aws_security_groups.airflow.ids #[var.security_group]

}
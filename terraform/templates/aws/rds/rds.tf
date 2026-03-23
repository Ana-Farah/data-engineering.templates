resource "random_password" "password" {
  length           = 23
  special          = false
}

resource "aws_db_instance" "rds_template" {
  allocated_storage       = var.allocated_storage
  max_allocated_storage   = var.max_allocated_storage
  storage_type            = var.storage_type
  storage_encrypted       = var.storage_encrypted
  engine                  = var.engine
  engine_version          = var.engine_version
  instance_class          = var.instance_class
  multi_az                = var.multi_az

  name                    = var.rds_name
  identifier              = var.identifier

  username                = var.db_user
  password                = random_password.password.result

  parameter_group_name    = var.parameter_group
  skip_final_snapshot     = var.skip_final_snapshot
  backup_retention_period = var.backup_retention_period
  backup_window           = var.backup_window
  maintenance_window      = var.maintenance_window
  enabled_cloudwatch_logs_exports = var.enabled_cloudwatch_logs_exports

  db_subnet_group_name    = var.subnet_group_name
  vpc_security_group_ids  = var.vpc_security_group_ids

  tags = {
    billing              = var.tag_billing
    owner                = var.tag_owner
    application          = var.tag_application
    function             = var.tag_function
    environment          = var.tag_environment
  }
}

resource "aws_db_snapshot" "rds_template" {
  db_instance_identifier = aws_db_instance.rds_template.id
  db_snapshot_identifier = "rds-template-test"
  
  tags = {
    billing              = var.tag_billing
    owner                = var.tag_owner
    application          = var.tag_application
    function             = var.tag_function
    environment          = var.tag_environment
  }
}

resource "aws_secretsmanager_secret" "rds_template" {
  name                   = var.secret_name
  description            = var.description
  
  tags = {
    billing              = var.tag_billing
    owner                = var.tag_owner
    application          = var.tag_application
    function             = var.tag_function
    environment          = var.tag_environment
  }
}

resource "aws_secretsmanager_secret_version" "rds_template" {
  secret_id              = aws_secretsmanager_secret.rds_template.id
  secret_string          = random_password.password.result
}
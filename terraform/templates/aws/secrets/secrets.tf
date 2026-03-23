resource "random_password" "password" {
  length           = 12
  special          = true
  override_special = "*&-_"
}

resource "aws_secretsmanager_secret" "service_account" {
  name                   = "${var.tag_environment}/${var.secret_name}"
  description            = var.description
  
  tags = {
    application          = var.tag_application
    billing              = var.tag_billing
    environment          = var.tag_environment
    function             = var.tag_function
    owner                = var.tag_owner
  }
}

resource "aws_secretsmanager_secret_version" "service_account" {
  secret_id              = aws_secretsmanager_secret.service_account.id
  secret_string          = "trino://${var.user_name}:${random_password.password.result}@${var.trino_host}/${var.catalog}?clientTags=${var.client_tags}&source=${var.source_name}&protocol=${var.protocol}"
}
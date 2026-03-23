resource "random_password" "password" {
  length           = 16
  special          = false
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
  secret_string          = jsonencode({
    "ldap_server"        = var.ldap_server
    "ldap_bind_user"     = var.ldap_bind_user
    "ldap_bind_password" = random_password.password.result
  })
}
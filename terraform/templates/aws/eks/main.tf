# Cluster initial setup
resource "aws_eks_cluster" "neon_cluster" {
  name     = var.cluster_name
  role_arn = var.role_arn
  version  = var.version

  vpc_config {
    subnet_ids              = var.subnet_ids
    endpoint_private_access = "true"
    endpoint_public_access  = "false"
    security_group_ids = var.security_group_ids
  }

  tags = {
    application   = var.tag_application
    billing       = var.tag_billing
    environment   = var.tag_environment
    function      = var.tag_function
    owner         = var.tag_owner
  }
}
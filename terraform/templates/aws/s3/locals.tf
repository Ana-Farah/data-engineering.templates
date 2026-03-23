locals {
  tags_mandatory = {
    application  = var.tag_application
    billing      = var.tag_billing
    environment  = var.tag_environment
    function     = var.tag_function
    owner        = var.tag_owner
    resourcetype = var.tag_resourcetype
  }
}

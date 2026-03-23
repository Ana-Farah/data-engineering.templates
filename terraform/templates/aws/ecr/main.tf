# Cluster initial setup
data "aws_caller_identity" "current" {}

resource "aws_ecr_repository" "data_template_image" {
  name = "${lookup(var.tag_owner_name, var.tag_owner)}/${var.tag_application}/${var.tag_function}${lookup(var.tag_internal, var.tag_customized)}"
  image_tag_mutability = var.image_tag_mutability

  encryption_configuration {
    encryption_type = var.encryption_type
  }

  image_scanning_configuration {
    scan_on_push = var.scan_on_push
  }

  tags = {
    application   = var.tag_application
    billing       = var.tag_billing
    environment   = var.tag_environment
    function      = var.tag_function
    owner         = var.tag_owner
    source        = var.tag_source
    customized    = var.tag_customized
  }
}

resource "null_resource" "docker_packaging" {

  provisioner "local-exec" {
    command = <<EOF
    aws ecr get-login-password --region ${var.aws_region} | docker login --username AWS --password-stdin ${data.aws_caller_identity.current.account_id}.dkr.ecr.${var.aws_region}.amazonaws.com
    docker pull "${var.external_docker_image}:${var.external_docker_image_version}"
    docker tag "${var.external_docker_image}:${var.external_docker_image_version}" "${aws_ecr_repository.data_template_image.repository_url}:${var.internal_docker_image_version}"
    docker push "${aws_ecr_repository.data_template_image.repository_url}:${var.internal_docker_image_version}"
    EOF
  }

  triggers = {
    "run_at" = timestamp()
  }

  depends_on = [
    aws_ecr_repository.data_template_image,
  ]
}
resource "aws_instance" "ec2_unique_name" {

  ami = data.aws_ami.aws_neon_ami.id

  count                = var.instance_count
  instance_type        = var.instance_type
  key_name             = var.instance_key_pair
  iam_instance_profile = var.iam_instance_profile
  user_data_base64     = filebase64(var.user_data_base64)

  monitoring              = var.instance_monitoring
  disable_api_termination = var.disable_api_termination

  vpc_security_group_ids = var.security_groups
  subnet_id              = var.subnet_ids[count.index]

  metadata_options {
    http_endpoint = var.meta_http_endpoint
    http_tokens   = var.meta_http_tokens
  }

  root_block_device {
    delete_on_termination = var.delete_on_termination
    encrypted             = var.encrypted
    volume_size           = var.volume_size
    volume_type           = var.volume_type
    iops                  = var.iops
    throughput            = var.throughput
  }

  #---------------EBS DEVICE VOLUME---------------

  tags = {
    #----------EC2 TAGS OBRIGATÓRIAS----------
    Name         = "${lookup(var.tag_owner_name, var.tag_owner)}-${var.tag_function}-${var.tag_environment}"
    billing      = var.tag_billing
    environment  = var.tag_environment
    owner        = var.tag_owner
    application  = var.tag_application
    function     = var.tag_function

  }

  #----------EBS TAGS OBRIGATÓRIAS----------
  volume_tags = {
    Name         = "ebs-${lookup(var.tag_owner_name, var.tag_owner)}-${var.tag_function}-${var.tag_environment}"
    billing      = var.tag_billing
    environment  = var.tag_environment
    owner        = var.tag_owner
    application  = var.tag_application
    function     = var.tag_function
  }
}
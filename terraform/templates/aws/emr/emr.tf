resource "aws_emr_cluster" "emr_unique_cluster" {
  name = var.Name
  release_label = var.release_label
  applications = var.applications
  termination_protection = var.termination_protection
  service_role = var.service_role

  ec2_attributes {
    key_name = var.key_name
    subnet_id = var.subnet_id
    additional_master_security_groups = var.master_security_groups
    additional_slave_security_groups = var.slave_security_groups
    instance_profile = var.instance_profile
  }

  master_instance_group {
    instance_type = var.master_instance_type
    instance_count = var.master_instance_count    
    ebs_config {
      size = var.master_ebs_size
      type = var.master_ebs_type
    }
  }
  
  core_instance_group {
    instance_type = var.core_instance_type
    instance_count = var.core_instance_count
    ebs_config {
      size = var.core_ebs_size
      type = var.core_ebs_type
    }
  }

  tags = {
    Name                = var.Name
    billing             = var.tag_billing
    owner               = var.tag_owner
    application         = var.tag_application
    function            = var.tag_function
    environment         = var.tag_environment
    for-use-with-amazon-emr-managed-policies = true
  }
}
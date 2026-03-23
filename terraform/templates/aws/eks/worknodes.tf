resource "aws_launch_template" "application" {
  name = var.launch_template_name
  key_name = var.keypair
  instance_type = var.instance_type
  user_data = filebase64("${path.module}/files/ssm-agent-install.sh")

  metadata_options {
    http_endpoint               = var.http_endpoint
    http_tokens                 = var.http_tokens
    http_put_response_hop_limit = var.hop_limit_value
  }

  tag_specifications {
    resource_type = "instance"

    tags = {
      Name         = var.tag_name 
      application  = var.tag_application
      billing      = var.tag_billing 
      environment  = var.tag_environment
      function     = var.tag_function
      owner        = var.tag_owner
    }
  }

  tag_specifications {
    resource_type = "volume"

    tags = {
      Name         = var.tag_name 
      application  = var.tag_application
      billing      = var.tag_billing 
      environment  = var.tag_environment
      function     = var.tag_function
      owner        = var.tag_owner
    }
  }

  block_device_mappings {
    device_name = "/dev/xvda"

    ebs {
      volume_size = 20
      volume_type = "gp3"
      encrypted   = "true"
    }
  }

  network_interfaces {
    associate_public_ip_address = false
  }
}

resource "aws_eks_node_group" "neon_nodegroup" {
  cluster_name    = aws_eks_cluster.neon_cluster.name
  node_group_name = "${var.node_name}-${count.index}"
  node_role_arn   = aws_iam_role.neon-eks-node-role.arn
  count = var.worknodes
  subnet_ids = var.subnet_ids
  ami_type = "AL2_x86_64"

  launch_template {
    id = aws_launch_template.example.id
    version = 1
  }
  
  scaling_config {
    desired_size = var.worknode_desired_size
    max_size     = var.worknode_max_size
    min_size     = var.worknode_min_size
  }

  tags = {
    Name         = var.tag_name
    application  = var.tag_application
    billing      = var.tag_billing
    environment  = var.tag_environment
    function     = var.tag_function
    owner        = var.tag_owner
  }

  depends_on = [
    aws_iam_role_policy_attachment.neon-AmazonEKSWorkerNodePolicy,
    aws_iam_role_policy_attachment.neon-AmazonEKS_CNI_Policy,
    aws_iam_role_policy_attachment.neon-AmazonEC2ContainerRegistryReadOnly,
    aws_iam_role_policy_attachment.neon-AmazonEC2RoleforSSM,
    aws_iam_role_policy_attachment.neon-AmazonSSMManagedInstanceCore
  ]
}
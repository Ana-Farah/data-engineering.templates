#-------------PROVIDER--------------
aws_region           = "us-east-1"

#---------ECR CONFIGURATION---------
image_tag_mutability = "IMMUTABLE"
encryption_type      = "KMS"
scan_on_push         = true

#---------DOCKER CONFIGURATION---------
external_docker_image         = "public.ecr.aws/eks-distro/kubernetes-csi/external-provisioner"
external_docker_image_version = "v2.1.1-eks-1-18-2"

internal_docker_image_version = "v2.1.1"

#------------- TAGS ----------------
tag_application      = "airflow"
tag_billing          = "tec_data_platform"
tag_environment      = "dev"
tag_function         = "efs-provisioner"
tag_owner            = "tec_data_platform"
tag_source           = "public.ecr.aws/eks-distro/kubernetes-csi/external-provisioner"
tag_customized       = "yes"
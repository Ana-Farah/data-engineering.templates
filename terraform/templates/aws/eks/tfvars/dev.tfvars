#-------------PROVIDER-------------
aws_region = "us-east-1"

#-------------PROVIDER-------------
cluster_name = "cluster-eks-datalake"
role_arn     = "arn:aws:iam::643763493128:role/eksClusterRole"
version      = "1.25"

#------------- WORKNODES-CONFIG -------------
worknodes = 1
worknode_desired_size = 1
worknode_max_size = 1
worknode_min_size = 1
node_name = "ng-us-east-1"
subnet_ids = ["subnet-01d824be677515e01", "subnet-012531921f6bce1e9"] #sn-neon-data-engineering-k8s-dev-virginia-a/sn-neon-data-engineering-k8s-dev-virginia-c
keypair = "data-platform-engineering-ec2-keypair-us-east-1"
security_group_ids = ["sg-09833af32157fcc2e"]

#------------- TAGS ----------
tag_name         = "worker-node-eks-data-dev"
tag_application  = "kubernetes-eks"
tag_billing      = "tec_engenharia_dados"
tag_environment  = "dev"
tag_function     = "eks"
tag_owner        = "tec_engenharia_dados"

#------------- COMPLEMENTOS ----------
addon_vpc_cni_name   = "vpc-cni"
addon_vpc_cni_version = "v1.12.2-eksbuild.1"
addon_core_dns_name   = "coredns"
addon_core_dns_version = "v1.9.3-eksbuild.2"
addon_kube_proxy_name   = "kube-proxy"
addon_kube_proxy_version = "v1.25.6-eksbuild.1"

#------------- ACM ----------
domain_name   = "*.de.in.devneon.com.br"

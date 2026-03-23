resource "aws_eks_addon" "vpc_cni" {
  cluster_name = aws_eks_cluster.neon_cluster.name
  addon_name   = var.addon_vpc_cni_name
  addon_version     = var.addon_vpc_cni_version
  resolve_conflicts = "OVERWRITE"
}

resource "aws_eks_addon" "coredns" {
  cluster_name = aws_eks_cluster.neon_cluster.name
  addon_name   = var.addon_core_dns_name
  addon_version     = var.addon_core_dns_version
  resolve_conflicts = "OVERWRITE"
}

resource "aws_eks_addon" "kube_proxy" {
  cluster_name = aws_eks_cluster.neon_cluster.name
  addon_name   = var.addon_kube_proxy_name
  addon_version     = var.addon_kube_proxy_version
  resolve_conflicts = "OVERWRITE"
}
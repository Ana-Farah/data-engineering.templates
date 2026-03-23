###############################################################
#----------------DADOS GRAVADOS PARA REUSO---------------------
###############################################################

# ------------- SERVIDOR-CONFIG -------------

output "instance_id" {
  description = "ID da instância"
  value       = aws_instance.ec2_unique_name[*].id
}

output "tags" {
  description = "Lista de tags"
  value       = aws_instance.ec2_unique_name[*].tags_all
}

output "root_volume_id" {
  description = "Lista de IDs de root volumes"
  value       = aws_instance.ec2_unique_name[*].root_block_device[*].volume_id
}

output "root_device_name" {
  description = "Lista de device names"
  value       = aws_instance.ec2_unique_name[*].root_block_device[*].device_name
}

#----------NETWORK----------

output "az" {
  description = "AZ da instância EC2"
  value       = aws_instance.ec2_unique_name[*].availability_zone
}

output "subnet_ids" {
  description = "Lista de IDs de subnets"
  value       = aws_instance.ec2_unique_name[*].subnet_id
}

output "instances_public_ips" {
  description = "Public IPs designados às instâncias"
  value       = aws_instance.ec2_unique_name[*].public_ip
}

output "private_ip" {
  description = "Private IPs designadas às instâncias"
  value       = aws_instance.ec2_unique_name[*].private_ip
}

output "public_dns" {
  description = "Lista de DNS publicos designados às instâncias"
  value       = aws_instance.ec2_unique_name[*].public_dns
}

output "security_group_ids" {
  description = "Lista de ids de VPC security groups designados às instâncias"
  value       = aws_instance.ec2_unique_name[*].vpc_security_group_ids
}
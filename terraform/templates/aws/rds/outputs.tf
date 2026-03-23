#----------------DADOS GRAVADOS PARA REUSO---------------------

#------------- RDS -------------

output "address" {
  description       = "O hostname da instância RDS"
  value             = aws_db_instance.rds_template.address
}

output "allocated_storage" {
  description       = "Quantidade de storage alocado"
  value             = aws_db_instance.rds_template.allocated_storage
}

output "az" {
  description = "Availability Zone da instância"
  value = aws_db_instance.rds_template.availability_zone
}

output "endpoint" {
  description = "Conexão endpoint no formato 'address:port'"
  value = aws_db_instance.rds_template.endpoint
}

output "instance_class" {
  description = "A classe de instância do RDS"
  value = aws_db_instance.rds_template.instance_class
}

output "db_name" {
  description = "Nome do database"
  value = aws_db_instance.rds_template.name
}

output "port" {
  description = "Porta do database"
  value = aws_db_instance.rds_template.port
}

output "engine" {
  description = "A engine usada"
  value = aws_db_instance.rds_template.engine
}

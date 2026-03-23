# # -- Repositorio comum do tfstate em SVC
# # -- comentar durante execução de testes
# terraform {
#   backend "s3" {
#     bucket         = "neon-terraform-tfstate-svc"
#     region         = "sa-east-1"
#     dynamodb_table = "terraform_lock_tb"
#   }
# }
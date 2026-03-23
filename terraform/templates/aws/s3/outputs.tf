###############################################################
#----------------DADOS GRAVADOS PARA REUSO---------------------
###############################################################

#------------- SERVIDOR-CONFIG -------------
output "bucket_id" {
  value = aws_s3_bucket.neon_s3_test.id
}
output "bucket_name" {
  value = aws_s3_bucket.neon_s3_test.bucket
}
output "region" {
  value = aws_s3_bucket.neon_s3_test.region
}
output "tags" {
  value = aws_s3_bucket.neon_s3_test.tags_all
}

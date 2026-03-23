resource "aws_s3_bucket" "neon_s3_test" {
  bucket = "${lookup(var.tag_owner_name, var.tag_owner)}-${var.tag_application}-${var.tag_function}-legacy-${var.tag_environment}" # nome do bucket
  acl    = var.acl
  tags   = local.tags_mandatory

  server_side_encryption_configuration {
    rule {
      apply_server_side_encryption_by_default {
        sse_algorithm = var.sse_algorithm
      }
    }
  }

  versioning {
    enabled = true
  }

  lifecycle_rule {
    id = "legacy-${var.tag_function}-policy"
    enabled = true

    # noncurrent_version_transition {
    #   days = 2
    #   storage_class = "INTELLIGENT_TIERING"
    # }

    # noncurrent_version_transition {
    #   days = 7
    #   storage_class = "GLACIER"
    # }

    expiration {
      days = 7
    }

    tags = local.tags_mandatory
  }
}

#-----------------------------------------
# CONFIGURA REGRA DE ACESSO AO BUCKET
#-----------------------------------------
resource "aws_s3_bucket_public_access_block" "neon_s3_rule" {
  bucket                  = aws_s3_bucket.neon_s3_test.id
  block_public_acls       = var.block_public_acls       # 01
  block_public_policy     = var.block_public_policy     # 03
  ignore_public_acls      = var.ignore_public_acls      # 02
  restrict_public_buckets = var.restrict_public_buckets # 04
}

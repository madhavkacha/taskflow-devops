# Practical 03 - Private encrypted S3 bucket with versioning and object recovery (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-03-tasks
# Starter folder: workshop-practicals/lab-03-s3-secure-versioning/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

locals {
  name_prefix = "${var.project_name}-${var.environment}-ws"
  suffix      = <CHANGES NEEDED>   # T1: the 8-character hex suffix taken from random_id.bucket_suffix
  bucket_name = "${local.name_prefix}-lab03-${local.suffix}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Practical   = "WS-Lab-03"
  }
}

resource "random_id" "bucket_suffix" {
  byte_length = <CHANGES NEEDED>   # T1: 4 bytes produce an 8-character hex suffix
}

resource "aws_s3_bucket" "this" {
  bucket = local.bucket_name

  # Lab convenience: lets `terraform destroy` remove all object versions.
  force_destroy = <CHANGES NEEDED>   # T2: let destroy remove the test objects and versions

  tags = {
    Name = local.bucket_name
  }
}

resource "aws_s3_bucket_public_access_block" "this" {
  bucket = aws_s3_bucket.this.id

  block_public_acls       = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  block_public_policy     = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  ignore_public_acls      = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  restrict_public_buckets = <CHANGES NEEDED>   # T2: all four public access blocks must be on
}

resource "aws_s3_bucket_ownership_controls" "this" {
  bucket = aws_s3_bucket.this.id

  rule {
    object_ownership = <CHANGES NEEDED>   # T2: the ownership setting from the requirements
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "this" {
  bucket = aws_s3_bucket.this.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = <CHANGES NEEDED>   # T2: default encryption algorithm from the requirements
    }
  }
}

resource "aws_s3_bucket_versioning" "this" {
  bucket = aws_s3_bucket.this.id

  versioning_configuration {
    status = <CHANGES NEEDED>   # T3: versioning must be on before the first object is written
  }
}

resource "aws_s3_object" "policy_v1" {
  bucket       = aws_s3_bucket.this.id
  key          = <CHANGES NEEDED>   # T4: the object key from the requirements
  content      = <CHANGES NEEDED>   # T4: the exact document text, including the trailing newline
  content_type = <CHANGES NEEDED>   # T4: the MIME type of a plain text document

  depends_on = <CHANGES NEEDED>   # T4: create the object only after versioning is enabled
}

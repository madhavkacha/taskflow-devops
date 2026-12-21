# Practical 07 - S3 Object Lock and a WORM vault with Governance retention (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-07-tasks
# Starter folder: workshop-practicals/lab-07-s3-object-lock/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

locals {
  name_prefix = "${var.project_name}-${var.environment}-ws"
  suffix      = <CHANGES NEEDED>   # T1: the 8-character hex suffix taken from random_id.bucket_suffix
  bucket_name = "${local.name_prefix}-lab07-${local.suffix}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Practical   = "WS-Lab-07"
  }
}

resource "random_id" "bucket_suffix" {
  byte_length = <CHANGES NEEDED>   # T1: 4 bytes produce an 8-character hex suffix
}

resource "aws_s3_bucket" "this" {
  bucket = local.bucket_name

  # Object Lock requires versioning at creation time.
  object_lock_enabled = <CHANGES NEEDED>   # T2: Object Lock can only be enabled when the bucket is created

  # Deliberately false: a WORM vault must not be wiped by accident.
  force_destroy = <CHANGES NEEDED>   # T2: a WORM vault must not be wiped by destroy

  tags = {
    Name = local.bucket_name
  }
}

resource "aws_s3_bucket_public_access_block" "this" {
  bucket = aws_s3_bucket.this.id

  block_public_acls       = <CHANGES NEEDED>   # T3: all four public access blocks must be on
  block_public_policy     = <CHANGES NEEDED>   # T3: all four public access blocks must be on
  ignore_public_acls      = <CHANGES NEEDED>   # T3: all four public access blocks must be on
  restrict_public_buckets = <CHANGES NEEDED>   # T3: all four public access blocks must be on
}

resource "aws_s3_bucket_ownership_controls" "this" {
  bucket = aws_s3_bucket.this.id

  rule {
    object_ownership = <CHANGES NEEDED>   # T3: the ownership setting from the requirements
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "this" {
  bucket = aws_s3_bucket.this.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = <CHANGES NEEDED>   # T3: default encryption algorithm from the requirements
    }
  }
}

resource "aws_s3_bucket_versioning" "this" {
  bucket = aws_s3_bucket.this.id

  versioning_configuration {
    status = <CHANGES NEEDED>   # T4: Object Lock requires versioning
  }
}

resource "aws_s3_bucket_object_lock_configuration" "this" {
  bucket = aws_s3_bucket.this.id

  rule {
    default_retention {
      mode = <CHANGES NEEDED>   # T5: the retention mode from the requirements
      days = <CHANGES NEEDED>   # T5: the retention period from the requirements
    }
  }

  depends_on = [aws_s3_bucket_versioning.this]
}

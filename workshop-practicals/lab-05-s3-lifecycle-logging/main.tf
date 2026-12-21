# Practical 05 - Lifecycle cost control and server access logging to a hardened bucket (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-05-tasks
# Starter folder: workshop-practicals/lab-05-s3-lifecycle-logging/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

locals {
  name_prefix      = "${var.project_name}-${var.environment}-ws"
  suffix           = <CHANGES NEEDED>   # T1: the 8-character hex suffix taken from random_id.bucket_suffix
  data_bucket_name = "${local.name_prefix}-lab05-data-${local.suffix}"
  logs_bucket_name = "${local.name_prefix}-lab05-logs-${local.suffix}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Practical   = "WS-Lab-05"
  }
}

data "aws_caller_identity" "current" {}

data "aws_iam_policy_document" "logs" {
  statement {
    # <CHANGES NEEDED> - T4: AllowS3ServerAccessLogDelivery - the logging.s3.amazonaws.com
    # principal may PutObject under logs/ in the logs bucket, restricted to your account and the
    # data bucket
  }

  statement {
    # <CHANGES NEEDED> - T4: DenyInsecureTransport - deny s3:* on the logs bucket when
    # aws:SecureTransport is false
  }
}

resource "random_id" "bucket_suffix" {
  byte_length = <CHANGES NEEDED>   # T1: 4 bytes produce an 8-character hex suffix
}

resource "aws_s3_bucket" "data" {
  bucket        = local.data_bucket_name
  force_destroy = <CHANGES NEEDED>   # T2: let destroy remove the test objects

  tags = {
    Name = local.data_bucket_name
    Role = "data"
  }
}

resource "aws_s3_bucket" "logs" {
  bucket        = local.logs_bucket_name
  force_destroy = <CHANGES NEEDED>   # T2: let destroy remove the test logs

  tags = {
    Name = local.logs_bucket_name
    Role = "logs"
  }
}

resource "aws_s3_bucket_public_access_block" "data" {
  bucket = aws_s3_bucket.data.id

  block_public_acls       = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  block_public_policy     = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  ignore_public_acls      = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  restrict_public_buckets = <CHANGES NEEDED>   # T2: all four public access blocks must be on
}

resource "aws_s3_bucket_public_access_block" "logs" {
  bucket = aws_s3_bucket.logs.id

  block_public_acls       = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  block_public_policy     = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  ignore_public_acls      = <CHANGES NEEDED>   # T2: all four public access blocks must be on
  restrict_public_buckets = <CHANGES NEEDED>   # T2: all four public access blocks must be on
}

resource "aws_s3_bucket_ownership_controls" "data" {
  bucket = aws_s3_bucket.data.id

  rule {
    object_ownership = <CHANGES NEEDED>   # T2: the ownership setting from the requirements
  }
}

resource "aws_s3_bucket_ownership_controls" "logs" {
  bucket = aws_s3_bucket.logs.id

  rule {
    object_ownership = <CHANGES NEEDED>   # T2: the ownership setting from the requirements
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "data" {
  bucket = aws_s3_bucket.data.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = <CHANGES NEEDED>   # T2: default encryption algorithm from the requirements
    }
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "logs" {
  bucket = aws_s3_bucket.logs.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = <CHANGES NEEDED>   # T2: default encryption algorithm from the requirements
    }
  }
}

resource "aws_s3_bucket_versioning" "data" {
  bucket = aws_s3_bucket.data.id

  versioning_configuration {
    status = <CHANGES NEEDED>   # T3: versioning on the data bucket
  }
}

resource "aws_s3_bucket_policy" "logs" {
  bucket = aws_s3_bucket.logs.id
  policy = <CHANGES NEEDED>   # T4: the logs bucket policy document you wrote

  depends_on = <CHANGES NEEDED>   # T4: attach the policy only after the public access block exists
}

resource "aws_s3_bucket_logging" "data" {
  bucket        = aws_s3_bucket.data.id
  target_bucket = <CHANGES NEEDED>   # T5: which bucket receives the access logs
  target_prefix = <CHANGES NEEDED>   # T5: the key prefix for delivered log objects

  depends_on = <CHANGES NEEDED>   # T5: enable logging only after the delivery policy exists
}

resource "aws_s3_bucket_lifecycle_configuration" "data" {
  bucket = aws_s3_bucket.data.id

  rule {
    # <CHANGES NEEDED> - T6: the logs-tier-and-expire rule - prefix logs/, STANDARD_IA at 30
    # days, GLACIER_IR at 90, expire at 365, noncurrent versions at 30/90, abort incomplete
    # uploads after 7 days
  }

  rule {
    # <CHANGES NEEDED> - T6: the uploads-expire rule - prefix uploads/, expire at 30 days, abort
    # incomplete uploads after 7 days
  }

  depends_on = [aws_s3_bucket_versioning.data]
}

resource "aws_s3_bucket_lifecycle_configuration" "logs" {
  bucket = aws_s3_bucket.logs.id

  rule {
    # <CHANGES NEEDED> - T7: the expire-access-logs rule - prefix logs/, expire at 30 days,
    # abort incomplete uploads after 7 days
  }
}

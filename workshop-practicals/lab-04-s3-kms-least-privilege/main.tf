# Practical 04 - Customer-managed KMS encryption with a least-privilege bucket policy (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-04-tasks
# Starter folder: workshop-practicals/lab-04-s3-kms-least-privilege/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

locals {
  name_prefix = "${var.project_name}-${var.environment}-ws"
  suffix      = <CHANGES NEEDED>   # T1: the 8-character hex suffix taken from random_id.bucket_suffix
  bucket_name = "${local.name_prefix}-lab04-${local.suffix}"
  kms_alias   = <CHANGES NEEDED>   # T1: the alias name from the naming contract (prefix it with alias/)
  role_name   = "${local.name_prefix}-lab04-app-${local.suffix}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Practical   = "WS-Lab-04"
  }
}

data "aws_caller_identity" "current" {}
data "aws_partition" "current" {}

data "aws_iam_policy_document" "kms" {
  statement {
    # <CHANGES NEEDED> - T2: AccountKeyAdministration - the account root principal, kms:* on *
  }

  statement {
    # <CHANGES NEEDED> - T2: AllowS3ServiceUse - the s3.amazonaws.com service principal, the
    # five KMS actions, and the StringEquals kms:ViaService condition for your region
  }
}

data "aws_iam_policy_document" "ec2_assume" {
  statement {
    # <CHANGES NEEDED> - T5: only ec2.amazonaws.com may call sts:AssumeRole
  }
}

data "aws_iam_policy_document" "bucket" {
  statement {
    # <CHANGES NEEDED> - T6: DenyInsecureTransport - deny s3:* for every principal on the bucket
    # and its objects when aws:SecureTransport is false
  }

  statement {
    # <CHANGES NEEDED> - T6: AllowAppListBucket - s3:ListBucket on the bucket for the
    # application role only
  }

  statement {
    # <CHANGES NEEDED> - T6: AllowAppReadWriteReports - s3:GetObject and s3:PutObject on the
    # reports/ prefix for the application role only
  }
}

resource "random_id" "bucket_suffix" {
  byte_length = <CHANGES NEEDED>   # T1: 4 bytes produce an 8-character hex suffix
}

resource "aws_kms_key" "this" {
  description             = "SSE-KMS key for the TaskFlow workshop Practical 04 bucket"
  deletion_window_in_days = <CHANGES NEEDED>   # T3: the shortest window AWS allows
  enable_key_rotation     = <CHANGES NEEDED>   # T3: annual automatic rotation
  policy                  = <CHANGES NEEDED>   # T3: the key policy document you wrote in Task 2

  tags = {
    Name = local.kms_alias
  }
}

resource "aws_kms_alias" "this" {
  name          = local.kms_alias
  target_key_id = <CHANGES NEEDED>   # T3: the key the alias points at
}

resource "aws_s3_bucket" "this" {
  bucket        = local.bucket_name
  force_destroy = <CHANGES NEEDED>   # T4: let destroy remove the test objects

  tags = {
    Name = local.bucket_name
  }
}

resource "aws_s3_bucket_public_access_block" "this" {
  bucket = aws_s3_bucket.this.id

  block_public_acls       = <CHANGES NEEDED>   # T4: all four public access blocks must be on
  block_public_policy     = <CHANGES NEEDED>   # T4: all four public access blocks must be on
  ignore_public_acls      = <CHANGES NEEDED>   # T4: all four public access blocks must be on
  restrict_public_buckets = <CHANGES NEEDED>   # T4: all four public access blocks must be on
}

resource "aws_s3_bucket_ownership_controls" "this" {
  bucket = aws_s3_bucket.this.id

  rule {
    object_ownership = <CHANGES NEEDED>   # T4: the ownership setting from the requirements
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "this" {
  bucket = aws_s3_bucket.this.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm     = <CHANGES NEEDED>   # T4: switch the bucket to a customer-managed key
      kms_master_key_id = <CHANGES NEEDED>   # T4: the ARN of your KMS key
    }

    # Cuts KMS API calls (and cost) for repeated uploads to the same bucket.
    bucket_key_enabled = <CHANGES NEEDED>   # T4: cut KMS API calls for repeated uploads
  }
}

resource "aws_iam_role" "app" {
  name               = local.role_name
  assume_role_policy = <CHANGES NEEDED>   # T5: the assume-role document you wrote

  tags = {
    Name = local.role_name
  }
}

resource "aws_s3_bucket_policy" "this" {
  bucket = aws_s3_bucket.this.id
  policy = <CHANGES NEEDED>   # T6: the bucket policy document you wrote

  depends_on = <CHANGES NEEDED>   # T6: attach the policy only after the public access block exists
}

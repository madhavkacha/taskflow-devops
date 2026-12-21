# Practical 06 - Private static website delivered by CloudFront with Origin Access Control (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-06-tasks
# Starter folder: workshop-practicals/lab-06-s3-cloudfront-site/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

locals {
  name_prefix = "${var.project_name}-${var.environment}-ws"
  suffix      = <CHANGES NEEDED>   # T1: the 8-character hex suffix taken from random_id.bucket_suffix
  bucket_name = "${local.name_prefix}-lab06-${local.suffix}"
  oac_name    = "${local.name_prefix}-lab06-oac-${local.suffix}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Practical   = "WS-Lab-06"
  }
}

data "aws_iam_policy_document" "bucket" {
  statement {
    # <CHANGES NEEDED> - T6: AllowCloudFrontServicePrincipalReadOnly - the
    # cloudfront.amazonaws.com principal may s3:GetObject on the bucket objects when
    # AWS:SourceArn is your distribution
  }

  statement {
    # <CHANGES NEEDED> - T6: DenyInsecureTransport - deny s3:* on the bucket and its objects
    # when aws:SecureTransport is false
  }
}

resource "random_id" "bucket_suffix" {
  byte_length = <CHANGES NEEDED>   # T1: 4 bytes produce an 8-character hex suffix
}

resource "aws_s3_bucket" "this" {
  bucket        = local.bucket_name
  force_destroy = <CHANGES NEEDED>   # T2: let destroy remove the test objects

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

resource "aws_s3_object" "index" {
  bucket       = aws_s3_bucket.this.id
  key          = "index.html"
  source       = <CHANGES NEEDED>   # T3: where the local index page lives, relative to the module
  etag         = <CHANGES NEEDED>   # T3: re-upload when the file content changes
  content_type = "text/html"
}

resource "aws_s3_object" "error" {
  bucket       = aws_s3_bucket.this.id
  key          = "error.html"
  source       = "${path.module}/website/error.html"
  etag         = filemd5("${path.module}/website/error.html")
  content_type = "text/html"
}

resource "aws_cloudfront_origin_access_control" "this" {
  name                              = local.oac_name
  description                       = "Origin Access Control for the TaskFlow Workshop Practical 06 bucket"
  origin_access_control_origin_type = <CHANGES NEEDED>   # T4: the kind of origin this OAC signs for
  signing_behavior                  = <CHANGES NEEDED>   # T4: sign every request to the origin
  signing_protocol                  = <CHANGES NEEDED>   # T4: the signing protocol from the requirements
}

resource "aws_cloudfront_distribution" "this" {
  enabled             = true
  is_ipv6_enabled     = true
  default_root_object = <CHANGES NEEDED>   # T5: the page served for /
  price_class         = <CHANGES NEEDED>   # T5: the cheapest price class that still serves your region
  comment             = "TaskFlow Workshop Practical 06 private static site"

  origin {
    domain_name              = aws_s3_bucket.this.bucket_regional_domain_name
    origin_id                = "s3-${aws_s3_bucket.this.bucket}"
    origin_access_control_id = <CHANGES NEEDED>   # T5: attach the OAC you created in Task 4
  }

  default_cache_behavior {
    target_origin_id       = "s3-${aws_s3_bucket.this.bucket}"
    viewer_protocol_policy = <CHANGES NEEDED>   # T5: send every HTTP viewer to HTTPS
    allowed_methods        = ["GET", "HEAD"]
    cached_methods         = ["GET", "HEAD"]
    cache_policy_id        = <CHANGES NEEDED>   # T5: the AWS managed CachingOptimized policy ID
    compress               = true
  }

  custom_error_response {
    error_code         = 403
    response_code      = 404
    response_page_path = <CHANGES NEEDED>   # T5: the custom error page for a 403
  }

  custom_error_response {
    error_code         = 404
    response_code      = 404
    response_page_path = <CHANGES NEEDED>   # T5: the custom error page for a 404
  }

  restrictions {
    geo_restriction {
      restriction_type = "none"
    }
  }

  viewer_certificate {
    cloudfront_default_certificate = true
    minimum_protocol_version       = <CHANGES NEEDED>   # T5: the TLS floor from the requirements
  }
}

resource "aws_s3_bucket_policy" "this" {
  bucket = aws_s3_bucket.this.id
  policy = <CHANGES NEEDED>   # T6: the bucket policy document you wrote

  depends_on = <CHANGES NEEDED>   # T6: attach the policy only after the public access block exists
}

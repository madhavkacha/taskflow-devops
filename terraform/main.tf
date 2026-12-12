locals {
  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "terraform"
    Course      = "DevOps-with-Cloud-Technologies"
  }
}

# ---------------------------------------------------------------------------
# S3 bucket: stores build artefacts and demonstrates safe bucket defaults.
# ---------------------------------------------------------------------------
resource "random_id" "bucket_suffix" {
  byte_length = 4
}

resource "aws_s3_bucket" "artifacts" {
  bucket = "${var.project_name}-${var.environment}-artifacts-${random_id.bucket_suffix.hex}"

  tags = {
    Name = "${var.project_name}-artifacts"
  }
}

resource "aws_s3_bucket_versioning" "artifacts" {
  bucket = aws_s3_bucket.artifacts.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "artifacts" {
  bucket = aws_s3_bucket.artifacts.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "artifacts" {
  bucket = aws_s3_bucket.artifacts.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# ---------------------------------------------------------------------------
# Security group: SSH from your IP only, HTTP/8000 for the demo app.
# ---------------------------------------------------------------------------
resource "aws_security_group" "taskflow" {
  name        = "${var.project_name}-${var.environment}-sg"
  description = "TaskFlow demo: SSH from admin IP, HTTP and app port public"

  ingress {
    description = "SSH from the lecturer/student public IP only"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.allowed_ssh_cidr]
  }

  ingress {
    description = "HTTP for the Ansible nginx demo and EC2 Docker demo"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    description = "TaskFlow container port"
    from_port   = var.app_port
    to_port     = var.app_port
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    description = "HTTP for apt and container registry redirects"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    description = "HTTPS for apt, Docker Hub and GitHub"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    description = "DNS lookups"
    from_port   = 53
    to_port     = 53
    protocol    = "udp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "${var.project_name}-${var.environment}-sg"
  }
}

# ---------------------------------------------------------------------------
# Optional EC2 instance (Practical 21 / stretch goal). Off by default to save cost.
# ---------------------------------------------------------------------------
resource "aws_iam_role" "ec2" {
  count = var.enable_ec2 ? 1 : 0

  name = "${var.project_name}-${var.environment}-ec2-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = {
        Service = "ec2.amazonaws.com"
      }
      Action = "sts:AssumeRole"
    }]
  })
}

# SSM lets you open a shell without exposing port 22. Good production habit.
resource "aws_iam_role_policy_attachment" "ssm" {
  count = var.enable_ec2 ? 1 : 0

  role       = aws_iam_role.ec2[0].name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
}

resource "aws_iam_instance_profile" "ec2" {
  count = var.enable_ec2 ? 1 : 0

  name = "${var.project_name}-${var.environment}-instance-profile"
  role = aws_iam_role.ec2[0].name
}

resource "aws_instance" "app" {
  count = var.enable_ec2 ? 1 : 0

  ami                    = var.ami_id
  instance_type          = var.instance_type
  key_name               = var.key_name != "" ? var.key_name : null
  vpc_security_group_ids = [aws_security_group.taskflow.id]
  iam_instance_profile   = aws_iam_instance_profile.ec2[0].name

  # __IMAGE__ is replaced with var.app_image at plan time.
  user_data = replace(file("${path.module}/../scripts/ec2-user-data.sh"), "__IMAGE__", var.app_image)

  user_data_replace_on_change = true

  lifecycle {
    precondition {
      condition     = var.ami_id != ""
      error_message = "Set ami_id in terraform.tfvars when enable_ec2 = true."
    }
  }

  tags = {
    Name = "${var.project_name}-${var.environment}-app"
  }
}

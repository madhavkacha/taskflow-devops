locals {
  # One short random suffix (8 hex characters) is generated for each
  # deployment and appended to every name that must be unique: the S3 bucket
  # (globally unique), and the security group, IAM role, instance profile and
  # EC2 Name tag (unique inside one AWS account). That lets the whole class
  # run terraform apply in a shared workshop account without name clashes.
  prefix = "${var.project_name}-${var.environment}"
  suffix = random_id.bucket_suffix.hex

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "terraform"
    Course      = "DevOps-with-Cloud-Technologies"
  }
}

# ---------------------------------------------------------------------------
# S3 bucket: stores build artefacts and demonstrates safe bucket defaults.
# S3 bucket names are globally unique, so the random suffix is mandatory.
# ---------------------------------------------------------------------------
resource "random_id" "bucket_suffix" {
  byte_length = 4
}

resource "aws_s3_bucket" "artifacts" {
  bucket = "${local.prefix}-artifacts-${local.suffix}"

  tags = {
    Name = "${local.prefix}-artifacts-${local.suffix}"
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
  # Security group names must be unique inside a VPC (one VPC per account by
  # default), so two students in the same account would clash on a fixed name.
  name        = "${local.prefix}-sg-${local.suffix}"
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
    Name = "${local.prefix}-sg-${local.suffix}"
  }
}

# ---------------------------------------------------------------------------
# EC2 instance (Practical 21): runs the image from Practical 16 via cloud-init.
# The AMI is looked up automatically, so the only value you must set is
# app_image. key_name is optional: without it you can still open the app URL,
# but you cannot SSH in (enable_ssm = true gives you a shell instead).
# ---------------------------------------------------------------------------
data "aws_ssm_parameter" "ubuntu_ami" {
  count = var.enable_ec2 && var.ami_id == "" ? 1 : 0

  # Canonical publishes this public parameter in every commercial region.
  name = "/aws/service/canonical/ubuntu/server/22.04/stable/current/amd64/hvm/ebs-gp2/ami-id"
}

# Optional: AWS Systems Manager role, so you can open a shell without port 22.
# Off by default because creating IAM resources needs extra permissions.
resource "aws_iam_role" "ec2" {
  count = var.enable_ssm ? 1 : 0

  # IAM names are unique per AWS account, so keep the random suffix too.
  name = "${local.prefix}-ec2-role-${local.suffix}"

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

resource "aws_iam_role_policy_attachment" "ssm" {
  count = var.enable_ssm ? 1 : 0

  role       = aws_iam_role.ec2[0].name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
}

resource "aws_iam_instance_profile" "ec2" {
  count = var.enable_ssm ? 1 : 0

  name = "${local.prefix}-instance-profile-${local.suffix}"
  role = aws_iam_role.ec2[0].name
}

resource "aws_instance" "app" {
  count = var.enable_ec2 ? 1 : 0

  ami                    = var.ami_id != "" ? var.ami_id : data.aws_ssm_parameter.ubuntu_ami[0].value
  instance_type          = var.instance_type
  key_name               = var.key_name != "" ? var.key_name : null
  vpc_security_group_ids = [aws_security_group.taskflow.id]
  iam_instance_profile   = var.enable_ssm ? aws_iam_instance_profile.ec2[0].name : null

  # __IMAGE__ is replaced with var.app_image at plan time.
  user_data = replace(file("${path.module}/../scripts/ec2-user-data.sh"), "__IMAGE__", var.app_image)

  user_data_replace_on_change = true

  lifecycle {
    precondition {
      condition     = var.app_image != "" && substr(var.app_image, 0, 5) != "YOUR_"
      error_message = "Push the image first (Practical 16), then set app_image = \"YOUR_USER/taskflow:1.0.0\" in terraform.tfvars."
    }
  }

  tags = {
    Name = "${local.prefix}-app-${local.suffix}"
  }
}

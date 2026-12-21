variable "aws_region" {
  description = "AWS region for the Ansible target instance."
  type        = string
  default     = "ap-south-1"

  validation {
    condition     = can(regex("^[a-z]{2}-[a-z]+-[0-9]$", var.aws_region))
    error_message = "aws_region must be a valid AWS region, for example ap-south-1."
  }
}

variable "project_name" {
  description = "Short lowercase prefix used in resource names and tags."
  type        = string
  default     = "taskflow"
}

variable "environment" {
  description = "Environment label used in names and tags."
  type        = string
  default     = "lab"
}

variable "key_name" {
  description = "Name of an existing EC2 key pair in this region (created with aws ec2 create-key-pair)."
  type        = string

  validation {
    condition     = can(regex("^[A-Za-z0-9._-]{3,255}$", var.key_name))
    error_message = "key_name must be the name of an existing EC2 key pair."
  }
}

variable "admin_cidr" {
  description = "Your public IPv4 address in CIDR form (/32) allowed to reach SSH port 22."
  type        = string

  validation {
    condition     = can(regex("^([0-9]{1,3}\\.){3}[0-9]{1,3}/32$", var.admin_cidr))
    error_message = "admin_cidr must be a single IPv4 address followed by /32, for example 203.0.113.10/32."
  }
}

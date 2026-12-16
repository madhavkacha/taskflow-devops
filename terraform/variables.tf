variable "aws_region" {
  description = "AWS region used for every resource."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Short prefix on resource names (lowercase, no spaces). A random suffix is added to every name that must be unique."
  type        = string
  default     = "taskflow"

  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{2,20}$", var.project_name))
    error_message = "project_name must be 3-21 characters: lowercase letters, digits and hyphens."
  }
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "test", "prod"], var.environment)
    error_message = "environment must be dev, test or prod."
  }
}

variable "allowed_ssh_cidr" {
  description = "Your public IP in CIDR form, e.g. 49.36.10.20/32. Never leave this at 0.0.0.0/0."
  type        = string

  validation {
    condition     = can(cidrhost(var.allowed_ssh_cidr, 0))
    error_message = "allowed_ssh_cidr must be valid CIDR, for example 49.36.10.20/32."
  }
}

variable "app_port" {
  description = "Port the TaskFlow container listens on."
  type        = number
  default     = 8000
}

variable "enable_ec2" {
  description = "Create the EC2 instance that runs TaskFlow (costs a few cents for a lab session)."
  type        = bool
  default     = false
}

variable "ami_id" {
  description = "Ubuntu AMI ID. Leave empty to auto-select the latest Ubuntu 22.04 LTS for your region."
  type        = string
  default     = ""
}

variable "enable_ssm" {
  description = "Create an IAM role so AWS Systems Manager can open a shell without SSH. Requires IAM write permissions."
  type        = bool
  default     = false
}

variable "instance_type" {
  description = "EC2 size. t3.micro is enough for this project."
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Existing EC2 key pair name. Leave empty to use AWS Systems Manager instead of SSH."
  type        = string
  default     = ""
}

variable "app_image" {
  description = "Container image that EC2 user-data will run (Docker Hub or GHCR). Push it in Practical 16 first."
  type        = string
  default     = "YOUR_DOCKERHUB_USER/taskflow:1.0.0"
}

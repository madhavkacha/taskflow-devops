variable "aws_region" {
  description = "AWS region for the workshop lab resources."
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

  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{2,20}$", var.project_name))
    error_message = "project_name must be 3-21 characters: lowercase letters, digits and hyphens."
  }
}

variable "environment" {
  description = "Environment label used in names and tags."
  type        = string
  default     = "lab"

  validation {
    condition     = contains(["dev", "test", "prod", "lab"], var.environment)
    error_message = "environment must be dev, test, prod or lab."
  }
}

variable "enable_nat_gateway" {
  description = "Create an Elastic IP, NAT Gateway and private default route. Costs money while running, so it defaults to false."
  type        = bool
  default     = false
}

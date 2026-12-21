# Practical 02 - EC2 web server with automatic public IP allocation (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-02-tasks
# Starter folder: workshop-practicals/lab-02-ec2-web-server/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

locals {
  name_prefix   = "${var.project_name}-${var.environment}-ws"
  suffix        = <CHANGES NEEDED>   # T1: the 8-character hex suffix taken from the random_id resource
  vpc_name      = "${local.name_prefix}-lab02-vpc-${local.suffix}"
  subnet_name   = "${local.name_prefix}-lab02-public-${local.suffix}"
  sg_name       = "${local.name_prefix}-lab02-web-sg-${local.suffix}"
  instance_name = "${local.name_prefix}-lab02-web-${local.suffix}"
  instance_type = <CHANGES NEEDED>   # T1: the free-tier-eligible instance size from the requirements

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Practical   = "WS-Lab-02"
  }
}

data "aws_availability_zones" "available" {
  state = <CHANGES NEEDED>   # T1: only Availability Zones that can host resources
}

data "aws_ami" "ubuntu" {
  most_recent = <CHANGES NEEDED>   # T1: always pick the newest matching AMI
  owners      = <CHANGES NEEDED>   # T1: the Canonical owner ID from the requirements

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

resource "random_id" "suffix" {
  byte_length = <CHANGES NEEDED>   # T1: 4 bytes produce an 8-character hex suffix
}

resource "aws_vpc" "this" {
  cidr_block           = <CHANGES NEEDED>   # T1: the VPC IPv4 range from the requirements (a /16)
  enable_dns_support   = <CHANGES NEEDED>   # T1: DNS resolution inside the VPC
  enable_dns_hostnames = <CHANGES NEEDED>   # T1: public DNS names for the instance

  tags = {
    Name = local.vpc_name
  }
}

resource "aws_internet_gateway" "this" {
  vpc_id = <CHANGES NEEDED>   # T1: the gateway must attach to your VPC

  tags = {
    Name = "${local.name_prefix}-lab02-igw-${local.suffix}"
  }
}

resource "aws_subnet" "public" {
  vpc_id                  = aws_vpc.this.id
  cidr_block              = <CHANGES NEEDED>   # T2: the public subnet range from the requirements
  availability_zone       = <CHANGES NEEDED>   # T2: the first Availability Zone from the data source
  map_public_ip_on_launch = <CHANGES NEEDED>   # T2: automatic public IPv4 on launch

  tags = {
    Name = local.subnet_name
  }
}

resource "aws_route_table" "public" {
  vpc_id = aws_vpc.this.id

  tags = {
    Name = "${local.name_prefix}-lab02-public-rt-${local.suffix}"
  }
}

resource "aws_route" "public_internet" {
  route_table_id         = aws_route_table.public.id
  destination_cidr_block = <CHANGES NEEDED>   # T2: the default route to the internet
  gateway_id             = <CHANGES NEEDED>   # T2: send that route to the Internet Gateway
}

resource "aws_route_table_association" "public" {
  subnet_id      = aws_subnet.public.id
  route_table_id = <CHANGES NEEDED>   # T2: associate the subnet with the public route table
}

resource "aws_security_group" "web" {
  name        = local.sg_name
  description = "Allow HTTP to the TaskFlow web server"
  vpc_id      = aws_vpc.this.id

  ingress {
    description = "HTTP from the internet"
    from_port   = <CHANGES NEEDED>   # T3: the only inbound port this lab opens
    to_port     = <CHANGES NEEDED>   # T3: the only inbound port this lab opens
    protocol    = "tcp"
    cidr_blocks = <CHANGES NEEDED>   # T3: who may reach that port (do not open SSH)
  }

  egress {
    description = "Allow all outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = local.sg_name
  }
}

resource "aws_instance" "web" {
  ami                         = data.aws_ami.ubuntu.id
  instance_type               = local.instance_type
  subnet_id                   = aws_subnet.public.id
  vpc_security_group_ids      = [aws_security_group.web.id]
  associate_public_ip_address = <CHANGES NEEDED>   # T4: the instance needs a public IPv4 address

  user_data = <<-USERDATA
    #!/bin/bash
    set -euxo pipefail
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -y
    apt-get install -y nginx
    cat > /var/www/html/index.html <<'HTML'
    <!doctype html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <title>TaskFlow web server</title>
    </head>
    <body>
      <h1>TaskFlow web server is running</h1>
      <p>Provisioned by Terraform on an EC2 instance with an automatically assigned public IPv4 address.</p>
    </body>
    </html>
    HTML
    systemctl enable --now nginx
  USERDATA

  user_data_replace_on_change = true

  metadata_options {
    http_endpoint               = "enabled"
    http_tokens                 = <CHANGES NEEDED>   # T4: require IMDSv2
    http_put_response_hop_limit = 1
  }

  root_block_device {
    encrypted             = <CHANGES NEEDED>   # T4: encrypt the root volume
    volume_type           = "gp3"
    volume_size           = 8
    delete_on_termination = true
  }

  tags = {
    Name = local.instance_name
  }

  depends_on = <CHANGES NEEDED>   # T4: wait for the internet route before the instance boots
}

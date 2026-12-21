# Practical 01 - VPC network foundation: subnets, routing and auto-assigned public IPs (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-01-tasks
# Starter folder: workshop-practicals/lab-01-vpc-network/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

locals {
  name_prefix = "${var.project_name}-${var.environment}-ws"
  suffix      = <CHANGES NEEDED>   # T1: the 8-character hex suffix taken from the random_id resource
  vpc_name    = "${local.name_prefix}-lab01-vpc-${local.suffix}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Practical   = "WS-Lab-01"
  }
}

data "aws_availability_zones" "available" {
  state = <CHANGES NEEDED>   # T1: only Availability Zones that can host resources
}

resource "random_id" "suffix" {
  byte_length = <CHANGES NEEDED>   # T1: 4 bytes produce an 8-character hex suffix
}

resource "aws_vpc" "this" {
  cidr_block           = <CHANGES NEEDED>   # T2: the VPC IPv4 range from the requirements (a /16)
  enable_dns_support   = <CHANGES NEEDED>   # T2: DNS resolution inside the VPC
  enable_dns_hostnames = <CHANGES NEEDED>   # T2: public DNS names for instances

  tags = {
    Name = local.vpc_name
  }
}

resource "aws_internet_gateway" "this" {
  vpc_id = <CHANGES NEEDED>   # T2: the gateway must attach to your VPC

  tags = {
    Name = "${local.name_prefix}-lab01-igw-${local.suffix}"
  }
}

resource "aws_subnet" "public" {
  count = <CHANGES NEEDED>   # T3: how many public subnets the requirements ask for

  vpc_id                  = aws_vpc.this.id
  cidr_block              = <CHANGES NEEDED>   # T3: carve /24 ranges out of the VPC range with cidrsubnet
  availability_zone       = <CHANGES NEEDED>   # T3: spread the subnets across the returned Availability Zones
  map_public_ip_on_launch = <CHANGES NEEDED>   # T3: the attribute that gives instances a public IPv4 automatically

  tags = {
    Name = "${local.name_prefix}-lab01-public-${count.index == 0 ? "a" : "b"}-${local.suffix}"
    Tier = "public"
  }
}

resource "aws_subnet" "private" {
  count = 2

  vpc_id                  = aws_vpc.this.id
  cidr_block              = <CHANGES NEEDED>   # T4: separate /24 ranges for the private tier
  availability_zone       = <CHANGES NEEDED>   # T4: spread the subnets across the returned Availability Zones
  map_public_ip_on_launch = <CHANGES NEEDED>   # T4: private subnets never auto-assign public IPv4 addresses

  tags = {
    Name = "${local.name_prefix}-lab01-private-${count.index == 0 ? "a" : "b"}-${local.suffix}"
    Tier = "private"
  }
}

resource "aws_route_table" "public" {
  vpc_id = aws_vpc.this.id

  tags = {
    Name = "${local.name_prefix}-lab01-public-rt-${local.suffix}"
  }
}

resource "aws_route" "public_internet" {
  route_table_id         = aws_route_table.public.id
  destination_cidr_block = <CHANGES NEEDED>   # T5: the default route every public subnet needs
  gateway_id             = <CHANGES NEEDED>   # T5: send that route to the Internet Gateway
}

resource "aws_route_table_association" "public" {
  count = <CHANGES NEEDED>   # T5: one association per public subnet

  subnet_id      = <CHANGES NEEDED>   # T5: associate every public subnet
  route_table_id = <CHANGES NEEDED>   # T5: with the public route table
}

# Optional NAT path for the private subnets. Disabled by default to keep the
# lab free: an idle NAT Gateway costs about USD 0.045 per hour in ap-south-1.
resource "aws_eip" "nat" {
  count = <CHANGES NEEDED>   # T6: create the EIP only when var.enable_nat_gateway is true

  domain = <CHANGES NEEDED>   # T6: an Elastic IP for use with a VPC

  tags = {
    Name = "${local.name_prefix}-lab01-nat-eip-${local.suffix}"
  }

  depends_on = [aws_internet_gateway.this]
}

resource "aws_nat_gateway" "this" {
  count = <CHANGES NEEDED>   # T6: create the NAT Gateway only when var.enable_nat_gateway is true

  allocation_id = <CHANGES NEEDED>   # T6: the Elastic IP allocation to use
  subnet_id     = <CHANGES NEEDED>   # T6: a NAT Gateway must live in a public subnet

  tags = {
    Name = "${local.name_prefix}-lab01-nat-${local.suffix}"
  }

  depends_on = [aws_internet_gateway.this]
}

resource "aws_route_table" "private" {
  count = <CHANGES NEEDED>   # T6: create the private route table only when var.enable_nat_gateway is true

  vpc_id = aws_vpc.this.id

  tags = {
    Name = "${local.name_prefix}-lab01-private-rt-${local.suffix}"
  }
}

resource "aws_route" "private_nat" {
  count = <CHANGES NEEDED>   # T6: create the private route only when var.enable_nat_gateway is true

  route_table_id         = aws_route_table.private[0].id
  destination_cidr_block = <CHANGES NEEDED>   # T6: the private default route for outbound traffic
  nat_gateway_id         = <CHANGES NEEDED>   # T6: the private default route through the NAT Gateway
}

resource "aws_route_table_association" "private" {
  count = <CHANGES NEEDED>   # T6: both private subnets, only when NAT is enabled

  subnet_id      = aws_subnet.private[count.index].id
  route_table_id = <CHANGES NEEDED>   # T6: associate each private subnet with the private route table
}

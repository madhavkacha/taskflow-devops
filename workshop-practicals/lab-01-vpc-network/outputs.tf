# Practical 01 - VPC network foundation: subnets, routing and auto-assigned public IPs (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-01-tasks
# Starter folder: workshop-practicals/lab-01-vpc-network/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

output "vpc_id" {
  description = "ID of the workshop VPC."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "vpc_cidr" {
  description = "IPv4 CIDR block of the VPC."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "internet_gateway_id" {
  description = "ID of the Internet Gateway attached to the VPC."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "public_subnet_ids" {
  description = "IDs of the two public subnets (auto-assign public IPv4 enabled)."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "private_subnet_ids" {
  description = "IDs of the two private subnets (no public IPv4 on launch)."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "public_route_table_id" {
  description = "ID of the public route table with the 0.0.0.0/0 route to the Internet Gateway."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "nat_gateway_id" {
  description = "ID of the NAT Gateway when enable_nat_gateway is true, otherwise the string disabled."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

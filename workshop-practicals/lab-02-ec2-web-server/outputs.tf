# Practical 02 - EC2 web server with automatic public IP allocation (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-02-tasks
# Starter folder: workshop-practicals/lab-02-ec2-web-server/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

output "instance_id" {
  description = "ID of the EC2 web server instance."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "public_ip" {
  description = "Automatically assigned public IPv4 address of the web server."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "public_dns" {
  description = "Public DNS name of the web server."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "website_url" {
  description = "HTTP URL served by the web server."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "subnet_id" {
  description = "ID of the public subnet that hosts the web server."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "security_group_id" {
  description = "ID of the web server security group."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "ami_id" {
  description = "Ubuntu 22.04 AMI selected for the instance."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

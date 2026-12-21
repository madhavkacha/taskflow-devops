output "instance_id" {
  description = "ID of the Ubuntu EC2 target instance."
  value       = aws_instance.target.id
}

output "public_ip" {
  description = "Automatically assigned public IPv4 address of the target instance."
  value       = aws_instance.target.public_ip
}

output "public_dns" {
  description = "Public DNS name of the target instance."
  value       = aws_instance.target.public_dns
}

output "ssh_user" {
  description = "Default SSH user for the Ubuntu AMI."
  value       = "ubuntu"
}

output "key_name" {
  description = "EC2 key pair name used by the target instance."
  value       = data.aws_key_pair.this.key_name
}

output "ami_id" {
  description = "Ubuntu 22.04 AMI selected for the target instance."
  value       = data.aws_ami.ubuntu.id
}

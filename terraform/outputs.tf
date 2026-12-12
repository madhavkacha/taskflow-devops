output "bucket_name" {
  description = "Name of the S3 artefact bucket."
  value       = aws_s3_bucket.artifacts.bucket
}

output "bucket_arn" {
  description = "ARN of the S3 artefact bucket."
  value       = aws_s3_bucket.artifacts.arn
}

output "security_group_id" {
  description = "ID of the TaskFlow security group."
  value       = aws_security_group.taskflow.id
}

output "instance_public_ip" {
  description = "Public IP of the EC2 instance (null when enable_ec2 = false)."
  value       = try(aws_instance.app[0].public_ip, null)
}

output "app_url" {
  description = "Browser URL for the deployed TaskFlow app (null when enable_ec2 = false)."
  value       = var.enable_ec2 ? "http://${aws_instance.app[0].public_ip}" : null
}

output "app_health_url" {
  description = "Health endpoint used while waiting for cloud-init to finish."
  value       = var.enable_ec2 ? "http://${aws_instance.app[0].public_ip}/health" : null
}

output "ssh_command" {
  description = "Ready-to-paste SSH command (null when enable_ec2 = false or key_name is empty)."
  value       = var.enable_ec2 && var.key_name != "" ? "ssh -i <your-key>.pem ubuntu@${aws_instance.app[0].public_ip}" : null
}

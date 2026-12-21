# Practical 04 - Customer-managed KMS encryption with a least-privilege bucket policy (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-04-tasks
# Starter folder: workshop-practicals/lab-04-s3-kms-least-privilege/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

output "bucket_name" {
  description = "Name of the SSE-KMS encrypted bucket."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "bucket_arn" {
  description = "ARN of the SSE-KMS encrypted bucket."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "bucket_region" {
  description = "Region where the bucket was created."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "kms_key_arn" {
  description = "ARN of the customer-managed KMS key."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "kms_key_id" {
  description = "Key ID of the customer-managed KMS key."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "kms_alias_name" {
  description = "Friendly alias for the customer-managed KMS key."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "app_role_name" {
  description = "Name of the lab application role."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "app_role_arn" {
  description = "ARN of the lab application role."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

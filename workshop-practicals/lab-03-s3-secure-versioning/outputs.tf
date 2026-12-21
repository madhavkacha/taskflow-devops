# Practical 03 - Private encrypted S3 bucket with versioning and object recovery (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-03-tasks
# Starter folder: workshop-practicals/lab-03-s3-secure-versioning/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

output "bucket_name" {
  description = "Name of the versioned bucket."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "bucket_arn" {
  description = "ARN of the versioned bucket."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "versioning_status" {
  description = "Versioning state configured on the bucket."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "object_key" {
  description = "Key of the initial Terraform-managed object."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

output "object_version_id" {
  description = "Version ID of the initial object created by Terraform."
  value       = <CHANGES NEEDED>   # T5: the matching resource attribute
}

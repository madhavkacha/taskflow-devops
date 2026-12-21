# Practical 05 - Lifecycle cost control and server access logging to a hardened bucket (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-05-tasks
# Starter folder: workshop-practicals/lab-05-s3-lifecycle-logging/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

output "data_bucket_name" {
  description = "Name of the data bucket with lifecycle rules and access logging enabled."
  value       = <CHANGES NEEDED>   # T8: the matching resource attribute
}

output "data_bucket_arn" {
  description = "ARN of the data bucket."
  value       = <CHANGES NEEDED>   # T8: the matching resource attribute
}

output "logs_bucket_name" {
  description = "Name of the hardened destination bucket for access logs."
  value       = <CHANGES NEEDED>   # T8: the matching resource attribute
}

output "logs_bucket_arn" {
  description = "ARN of the logs bucket."
  value       = <CHANGES NEEDED>   # T8: the matching resource attribute
}

output "versioning_status" {
  description = "Versioning state configured on the data bucket."
  value       = <CHANGES NEEDED>   # T8: the matching resource attribute
}

output "lifecycle_rule_ids" {
  description = "IDs of the lifecycle rules configured on the data bucket."
  value       = <CHANGES NEEDED>   # T8: the matching resource attribute
}

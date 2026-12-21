# Practical 07 - S3 Object Lock and a WORM vault with Governance retention (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-07-tasks
# Starter folder: workshop-practicals/lab-07-s3-object-lock/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

output "bucket_name" {
  description = "Name of the Object Lock enabled bucket."
  value       = <CHANGES NEEDED>   # T6: the matching resource attribute
}

output "bucket_arn" {
  description = "ARN of the Object Lock enabled bucket."
  value       = <CHANGES NEEDED>   # T6: the matching resource attribute
}

output "object_lock_mode" {
  description = "Default Object Lock retention mode."
  value       = <CHANGES NEEDED>   # T6: the matching resource attribute
}

output "retention_days" {
  description = "Default Object Lock retention period in days."
  value       = <CHANGES NEEDED>   # T6: the matching resource attribute
}

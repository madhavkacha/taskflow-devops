# Practical 06 - Private static website delivered by CloudFront with Origin Access Control (starter)
#
# Every <CHANGES NEEDED> value is yours to supply; the rest is the tested structure.
# Instructions: docs/workshop-student-guide.html#lab-06-tasks
# Starter folder: workshop-practicals/lab-06-s3-cloudfront-site/
# `terraform fmt` and `terraform validate` fail until every marker is replaced - that is expected.

output "bucket_name" {
  description = "Name of the private website bucket."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "bucket_arn" {
  description = "ARN of the private website bucket."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "distribution_id" {
  description = "ID of the CloudFront distribution."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "distribution_domain_name" {
  description = "CloudFront domain name that serves the site."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "website_url" {
  description = "HTTPS URL of the static site."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

output "oac_id" {
  description = "ID of the CloudFront Origin Access Control."
  value       = <CHANGES NEEDED>   # T7: the matching resource attribute
}

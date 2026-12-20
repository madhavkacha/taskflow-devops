# S3 Practical 08 — Cross-region replication with dual providers (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-08-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   source bucket: ${var.project_name}-${var.environment}-s3-lab08-src-${local.suffix} (primary provider, ap-south-1).
#   replica bucket: ${var.project_name}-${var.environment}-s3-lab08-replica-${local.suffix} (provider = aws.replica, us-east-1).
#   role: ${var.project_name}-${var.environment}-s3-lab08-repl-${local.suffix}; inline policy ${role}-policy; Practical = "S3-Lab-08".
#
# Required outputs (see outputs.tf):
#   source_bucket_name
#   source_bucket_arn
#   replica_bucket_name
#   replica_bucket_arn
#   replica_region
#   replication_role_arn

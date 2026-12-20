# S3 Practical 06 — Server access logging to a hardened log bucket (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-06-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   data bucket: ${var.project_name}-${var.environment}-s3-lab06-data-${local.suffix} (for example taskflow-lab-s3-lab06-data-1d2953ed).
#   logs bucket: ${var.project_name}-${var.environment}-s3-lab06-logs-${local.suffix}; target prefix logs/; Practical = "S3-Lab-06".
#
# Required outputs (see outputs.tf):
#   data_bucket_name
#   data_bucket_arn
#   logs_bucket_name
#   logs_bucket_arn

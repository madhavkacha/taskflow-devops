# S3 Practical 07 — Event notifications to an encrypted SQS queue (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-07-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab07-${local.suffix}.
#   queue: ${var.project_name}-${var.environment}-s3-lab07-events-${local.suffix}; notification filter prefix uploads/; Practical = "S3-Lab-07".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   queue_name
#   queue_url
#   queue_arn

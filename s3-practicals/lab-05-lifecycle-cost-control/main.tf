# S3 Practical 05 — Lifecycle policies for cost control (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-05-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab05-${local.suffix} (for example taskflow-lab-s3-lab05-a62c4e17).
#   lifecycle rule IDs: logs-tier-and-expire and uploads-expire; bucket tag Name = local.bucket_name; Practical = "S3-Lab-05".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   lifecycle_rule_ids

# S3 Practical 03 — Customer-managed KMS encryption (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-03-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab03-${local.suffix}.
#   KMS alias: alias/${var.project_name}-${var.environment}-s3-lab03-${local.suffix}; Practical = "S3-Lab-03"; key tag Name = local.kms_alias.
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   kms_key_arn
#   kms_key_id
#   kms_alias_name

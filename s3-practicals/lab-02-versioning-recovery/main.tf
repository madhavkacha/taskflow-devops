# S3 Practical 02 — Versioning and accidental-delete recovery (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-02-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab02-${local.suffix} (for example taskflow-lab-s3-lab02-7b3d9c41).
#   object key: documents/policy.txt; bucket tag Name = local.bucket_name; Practical = "S3-Lab-02".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   versioning_status
#   object_key
#   object_version_id

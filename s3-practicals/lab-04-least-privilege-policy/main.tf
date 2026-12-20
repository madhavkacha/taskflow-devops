# S3 Practical 04 — Least-privilege bucket policy and TLS deny (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-04-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab04-${local.suffix}.
#   role: ${var.project_name}-${var.environment}-s3-lab04-app-${local.suffix}; bucket tag Name = local.bucket_name; role tag Name = local.role_name; Practical = "S3-Lab-04".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   app_role_name
#   app_role_arn

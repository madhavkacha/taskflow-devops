# S3 Practical 01 — Private encrypted bucket baseline (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-01-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab01-${local.suffix} (for example taskflow-lab-s3-lab01-156a1161).
#   local.common_tags: Project, Environment, ManagedBy = "Terraform", Practical = "S3-Lab-01"; bucket tag Name = local.bucket_name.
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   bucket_region

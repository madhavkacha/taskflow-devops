# S3 Practical 10 — Object Lock and WORM vault with Governance retention (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-10-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab10-${local.suffix} (for example taskflow-lab-s3-lab10-271f7bf5).
#   test key uploaded with the CLI only: legal/record.txt; bucket tag Name = local.bucket_name; Practical = "S3-Lab-10".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   object_lock_mode
#   retention_days

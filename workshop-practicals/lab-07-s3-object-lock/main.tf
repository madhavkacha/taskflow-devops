# Practical 07 — S3 Object Lock and a WORM vault with Governance retention (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/workshop-student-guide.html#lab-07-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4); local.name_prefix = "${var.project_name}-${var.environment}-ws".
#   bucket: ${local.name_prefix}-lab07-${local.suffix}; test key audit/record-001.txt; bucket tag Name = local.bucket_name; Practical = "WS-Lab-07".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   object_lock_mode
#   retention_days

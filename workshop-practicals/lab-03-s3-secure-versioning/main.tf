# Practical 03 — Private encrypted S3 bucket with versioning and object recovery (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/workshop-student-guide.html#lab-03-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4); local.name_prefix = "${var.project_name}-${var.environment}-ws".
#   bucket: ${local.name_prefix}-lab03-${local.suffix} (for example taskflow-lab-ws-lab03-7f8fe433).
#   object key: documents/policy.txt; bucket tag Name = local.bucket_name; Practical = "WS-Lab-03".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   versioning_status
#   object_key
#   object_version_id

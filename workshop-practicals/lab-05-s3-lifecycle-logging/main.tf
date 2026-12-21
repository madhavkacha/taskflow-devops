# Practical 05 — Lifecycle cost control and server access logging to a hardened bucket (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/workshop-student-guide.html#lab-05-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4); local.name_prefix = "${var.project_name}-${var.environment}-ws".
#   data bucket: ${local.name_prefix}-lab05-data-${local.suffix}; logs bucket: ${local.name_prefix}-lab05-logs-${local.suffix}.
#   data bucket tags Name = local.data_bucket_name and Role = "data"; logs bucket tags Name = local.logs_bucket_name and Role = "logs"; Practical = "WS-Lab-05".
#
# Required outputs (see outputs.tf):
#   data_bucket_name
#   data_bucket_arn
#   logs_bucket_name
#   logs_bucket_arn
#   versioning_status
#   lifecycle_rule_ids

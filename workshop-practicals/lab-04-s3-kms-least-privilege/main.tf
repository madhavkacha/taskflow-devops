# Practical 04 — Customer-managed KMS encryption with a least-privilege bucket policy (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/workshop-student-guide.html#lab-04-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4); local.name_prefix = "${var.project_name}-${var.environment}-ws".
#   bucket: ${local.name_prefix}-lab04-${local.suffix}; KMS alias: alias/${local.name_prefix}-lab04-${local.suffix}; role: ${local.name_prefix}-lab04-app-${local.suffix}.
#   bucket tag Name = local.bucket_name; key tag Name = local.kms_alias; role tag Name = local.role_name; Practical = "WS-Lab-04".
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   bucket_region
#   kms_key_arn
#   kms_key_id
#   kms_alias_name
#   app_role_name
#   app_role_arn

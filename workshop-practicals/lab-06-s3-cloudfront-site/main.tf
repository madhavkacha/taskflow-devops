# Practical 06 — Private static website delivered by CloudFront with Origin Access Control (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/workshop-student-guide.html#lab-06-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4); local.name_prefix = "${var.project_name}-${var.environment}-ws".
#   bucket: ${local.name_prefix}-lab06-${local.suffix}; OAC: ${local.name_prefix}-lab06-oac-${local.suffix}; origin ID: s3-<bucket name>.
#   bucket tag Name = local.bucket_name; Practical = "WS-Lab-06"; distribution comment TaskFlow Workshop Practical 06 private static site.
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   distribution_id
#   distribution_domain_name
#   website_url
#   oac_id

# S3 Practical 09 — Private static website with CloudFront OAC (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/s3-student-guide.html#lab-09-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.bucket_suffix.hex (byte_length = 4).
#   bucket: ${var.project_name}-${var.environment}-s3-lab09-${local.suffix} (for example taskflow-lab-s3-lab09-8c2f0a71).
#   OAC: ${var.project_name}-${var.environment}-s3-lab09-oac-${local.suffix}; Practical = "S3-Lab-09".
#   Object keys: index.html and error.html, sourced from website/index.html and website/error.html.
#
# Required outputs (see outputs.tf):
#   bucket_name
#   bucket_arn
#   distribution_id
#   distribution_domain_name
#   website_url
#   oac_id

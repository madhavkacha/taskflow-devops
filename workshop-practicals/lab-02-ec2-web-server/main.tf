# Practical 02 — EC2 web server with automatic public IP allocation (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/workshop-student-guide.html#lab-02-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.suffix.hex (byte_length = 4); local.name_prefix = "${var.project_name}-${var.environment}-ws".
#   VPC ${local.name_prefix}-lab02-vpc-${local.suffix}, subnet ...-lab02-public-${local.suffix}, security group ...-lab02-web-sg-${local.suffix}, instance ...-lab02-web-${local.suffix}.
#   Instance type t3.micro; Practical = "WS-Lab-02".
#
# Required outputs (see outputs.tf):
#   instance_id
#   public_ip
#   public_dns
#   website_url
#   subnet_id
#   security_group_id
#   ami_id

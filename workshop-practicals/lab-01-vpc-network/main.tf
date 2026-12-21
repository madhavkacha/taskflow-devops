# Practical 01 — VPC network foundation: subnets, routing and auto-assigned public IPs (starter).
#
# Ready to use: versions.tf, variables.tf, terraform.tfvars.example.
# Your work goes in this file and outputs.tf.
# Follow the tasks in docs/workshop-student-guide.html#lab-01-tasks (open the HTML guide in a browser).
#
# Naming contract (checked by the verification steps):
#   local.suffix = random_id.suffix.hex (byte_length = 4).
#   VPC: ${var.project_name}-${var.environment}-ws-lab01-vpc-${local.suffix}; Internet Gateway: ...-lab01-igw-${local.suffix}; public route table: ...-lab01-public-rt-${local.suffix}.
#   Public subnets: ...-lab01-public-a-${local.suffix} and ...-lab01-public-b-${local.suffix}; private subnets: ...-lab01-private-a-${local.suffix} and ...-lab01-private-b-${local.suffix}; Practical = "WS-Lab-01".
#
# Required outputs (see outputs.tf):
#   vpc_id
#   vpc_cidr
#   internet_gateway_id
#   public_subnet_ids
#   private_subnet_ids
#   public_route_table_id
#   nat_gateway_id

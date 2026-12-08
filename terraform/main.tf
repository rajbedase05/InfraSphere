
resource "aws_vpc" "infrasphere_vpc" {
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = true

  tags = {
    Name    = "infrasphere-vpc"
    Project = var.project_name
  }
}

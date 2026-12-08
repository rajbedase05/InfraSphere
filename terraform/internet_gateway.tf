
# InfraSphere - Internet Gateway

resource "aws_internet_gateway" "infrasphere_igw" {
  vpc_id = aws_vpc.infrasphere_vpc.id

  tags = {
    Name    = "infrasphere-igw"
    Project = var.project_name
  }
}

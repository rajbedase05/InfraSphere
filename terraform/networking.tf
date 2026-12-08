
# InfraSphere - Network Subnets

resource "aws_subnet" "public_subnet" {
  vpc_id                  = aws_vpc.infrasphere_vpc.id
  cidr_block              = "10.20.1.0/24"
  availability_zone       = "ap-south-1a"
  map_public_ip_on_launch = true

  tags = {
    Name    = "infrasphere-public-subnet"
    Project = var.project_name
    Type    = "Public"
  }
}

resource "aws_subnet" "private_subnet" {
  vpc_id            = aws_vpc.infrasphere_vpc.id
  cidr_block        = "10.20.2.0/24"
  availability_zone = "ap-south-1a"

  tags = {
    Name    = "infrasphere-private-subnet"
    Project = var.project_name
    Type    = "Private"
  }
}

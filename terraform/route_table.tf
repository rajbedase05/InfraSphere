
# InfraSphere - Public Route Table

resource "aws_route_table" "public_rt" {
  vpc_id = aws_vpc.infrasphere_vpc.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.infrasphere_igw.id
  }

  tags = {
    Name    = "infrasphere-public-rt"
    Project = var.project_name
  }
}

# InfraSphere - Private Route Table

resource "aws_route_table" "private_rt" {
  vpc_id = aws_vpc.infrasphere_vpc.id

  tags = {
    Name    = "infrasphere-private-rt"
    Project = var.project_name
  }
}

# Public Subnet Association

resource "aws_route_table_association" "public_association" {
  subnet_id      = aws_subnet.public_subnet.id
  route_table_id = aws_route_table.public_rt.id
}

# Private Subnet Association

resource "aws_route_table_association" "private_association" {
  subnet_id      = aws_subnet.private_subnet.id
  route_table_id = aws_route_table.private_rt.id
}


# InfraSphere - Public Security Group

resource "aws_security_group" "public_sg" {
  name        = "infrasphere-public-sg"
  description = "Security group for public EC2 server"
  vpc_id      = aws_vpc.infrasphere_vpc.id



  ingress {
    description = "HTTP access"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name    = "infrasphere-public-sg"
    Project = var.project_name
  }
}

# InfraSphere - Private Security Group

resource "aws_security_group" "private_sg" {
  name        = "infrasphere-private-sg"
  description = "Security group for private EC2 server"
  vpc_id      = aws_vpc.infrasphere_vpc.id

  ingress {
    description     = "SSH only from public security group"
    from_port       = 22
    to_port         = 22
    protocol        = "tcp"
    security_groups = [aws_security_group.public_sg.id]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name    = "infrasphere-private-sg"
    Project = var.project_name
  }
}

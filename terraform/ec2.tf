
# InfraSphere - Ubuntu EC2 Server

data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-noble-24.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

resource "aws_instance" "ubuntu_server" {
  ami                         = data.aws_ami.ubuntu.id
  instance_type               = "t3.micro"
  subnet_id                   = aws_subnet.public_subnet.id
  vpc_security_group_ids      = [aws_security_group.public_sg.id]
  iam_instance_profile        = aws_iam_instance_profile.ec2_profile.name
  associate_public_ip_address = true

  root_block_device {
    volume_size = 12
    volume_type = "gp3"
    encrypted   = true
  }

  metadata_options {
    http_tokens = "required"
  }

  tags = {
    Name    = "infrasphere-ubuntu-server"
    Project = var.project_name
    Role    = "CloudOps-Server"
  }
}
resource "aws_iam_role_policy_attachment" "cloudwatch_agent" {
  role       = "InfraSphere-EC2-Role"
  policy_arn = "arn:aws:iam::aws:policy/CloudWatchAgentServerPolicy"
}
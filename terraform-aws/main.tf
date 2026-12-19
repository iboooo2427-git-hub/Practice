provider "aws" {
  region = "ap-southeast-2"
}

locals {
  allowed_ports = [22, 80, 443, 8000]
}

resource "aws_security_group" "app_sg" {
  name        = "app-security-group"
  description = "Allow only ports 22, 80, 443, and 8000"

  dynamic "ingress" {
    for_each = toset(local.allowed_ports)
    content {
      from_port   = ingress.value
      to_port     = ingress.value
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

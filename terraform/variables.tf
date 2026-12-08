
variable "aws_region" {
  description = "AWS deployment region"
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "InfraSphere project name"
  type        = string
  default     = "InfraSphere"
}

variable "vpc_cidr" {
  description = "CIDR block for InfraSphere VPC"
  type        = string
  default     = "10.20.0.0/16"
}

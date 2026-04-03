terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "kms_key_arn" {
  type = string
}

resource "aws_eks_cluster" "platform" {
  name     = "doit-platform-eks"
  role_arn = "arn:aws:iam::123456789012:role/doit-platform-eks"
  version  = "1.29"

  vpc_config {
    endpoint_private_access = true
    endpoint_public_access  = false
    subnet_ids = ["subnet-aaaa1111", "subnet-bbbb2222", "subnet-cccc3333"]
  }

  encryption_config {
    provider {
      key_arn = var.kms_key_arn
    }
    resources = ["secrets"]
  }
}

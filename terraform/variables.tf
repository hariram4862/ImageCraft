variable "region" {
  description = "AWS region where resources are created"
  type        = string
  default     = "us-east-1"
}

variable "vpc_cidr" {
  type    = string
  default = "10.100.0.0/16"
}

variable "public_subnet_cidrs" {
  type    = list(string)
  default = ["10.100.1.0/24", "10.100.2.0/24"]
}

variable "db_subnet_cidrs" {
  type    = list(string)
  default = ["10.100.3.0/24", "10.100.4.0/24"]
}

variable "s3_bucket_name" {
  type    = string
  default = "imagecraft-resizer-assets"
}

variable "ecr_repo" {
  type    = string
  default = "imagecraft-resizer"
}

variable "image_tag" {
  type    = string
  default = "latest"
}

variable "task_cpu" {
  type    = number
  default = 512
}

variable "task_memory" {
  type    = number
  default = 1024
}

variable "desired_count" {
  type    = number
  default = 2
}

variable "log_level" {
  type    = string
  default = "info"
}

variable "db_engine" {
  type    = string
  default = "postgres"
}

variable "db_engine_version" {
  type    = string
  default = "15.5"
}

variable "db_instance_class" {
  type    = string
  default = "db.t4g.micro"
}

variable "db_name" {
  type    = string
  default = "imagecraft"
}

variable "db_username" {
  type    = string
  default = "postgres"
}

variable "db_password" {
  type      = string
  sensitive = true
}

variable "eks_cluster_name" {
  type    = string
  default = "imagecraft-eks"
}

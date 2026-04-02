terraform {
  required_version = ">= 1.5"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

module "network" {
  source = "./modules/network"

  vpc_cidr            = var.vpc_cidr
  public_subnet_cidrs = var.public_subnet_cidrs
  db_subnet_cidrs     = var.db_subnet_cidrs
}

module "storage" {
  source = "./modules/storage"

  s3_bucket_name = var.s3_bucket_name
  ecr_repo       = var.ecr_repo
}

module "database" {
  source = "./modules/database"

  db_subnet_ids        = module.network.db_subnet_ids
  db_security_group_id = module.network.db_security_group_id
  db_engine            = var.db_engine
  db_engine_version    = var.db_engine_version
  db_instance_class    = var.db_instance_class
  db_name              = var.db_name
  db_username          = var.db_username
  db_password          = var.db_password
}

module "ecs" {
  source = "./modules/ecs"

  region                = var.region
  image_tag             = var.image_tag
  task_cpu              = var.task_cpu
  task_memory           = var.task_memory
  desired_count         = var.desired_count
  log_level             = var.log_level
  public_subnet_ids     = module.network.public_subnet_ids
  vpc_id                = module.network.vpc_id
  lb_security_group_id  = module.network.lb_security_group_id
  ecs_security_group_id = module.network.ecs_security_group_id
  s3_bucket_name        = module.storage.s3_bucket_name
  s3_bucket_arn         = module.storage.s3_bucket_arn
  ecr_repository_url    = module.storage.ecr_repository_url
  database_url          = "postgresql+asyncpg://${var.db_username}:${var.db_password}@${module.database.rds_endpoint}/${var.db_name}"
}

module "eks" {
  source = "./modules/eks"

  cluster_name = var.eks_cluster_name
  subnet_ids   = concat(module.network.public_subnet_ids, module.network.db_subnet_ids)
}

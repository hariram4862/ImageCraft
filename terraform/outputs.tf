output "vpc_id" {
  value = module.network.vpc_id
}

output "ecs_cluster_id" {
  value = module.ecs.ecs_cluster_id
}

output "ecs_service_name" {
  value = module.ecs.ecs_service_name
}

output "alb_dns" {
  value = module.ecs.alb_dns
}

output "s3_bucket" {
  value = module.storage.s3_bucket_name
}

output "rds_endpoint" {
  value = module.database.rds_endpoint
}

output "eks_cluster_name" {
  value = module.eks.cluster_name
}

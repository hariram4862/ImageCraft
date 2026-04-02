# Infra Blueprint

This folder captures the AWS-native stack that powers ImageCraft Resizer in production. The path from code to deployment spans container build, ECS/EKS orchestration, and the observability/metadata systems outlined below.

## Architecture overview

- **Object storage:** All resized artifacts are uploaded to a versioned Amazon S3 bucket (`terraform` creates `imagecraft-resizer-assets`), keeping a durable copy for downstream consumption and audit trails.
- **Metadata persistence:** Each resize request writes a record into Amazon RDS for PostgreSQL. The schema is defined in the application and the database instance is deployed via Terraform.
- **Service hosting:** We maintain both ECS and EKS deployment definitions:
  - ECS provides the default production path, with an autoscaled service fronted by Application Load Balancer and IAM roles that allow S3/RDS access.
  - EKS (see `k8s/`) enables horizontal pod autoscaling, Prometheus scraping, and Grafana dashboards for Kubernetes-specific environments.
- **Monitoring & logging:** Prometheus metrics are emitted by the FastAPI app and scraped either by Prometheus Operator in EKS or by managed Amazon Managed Service for Prometheus. Logs are forwarded to CloudWatch (or an EFK stack) via sidecar collectors.

## CI/CD & delivery

The `.github/workflows/ci.yml` steps through lint/test/build/publish. Every push should:
  1. Run unit tests (`pytest`) in a clean Python 3.12 container.
  2. Build and push the Docker artifact to Amazon ECR with semantic tags.
  3. Run Terraform plan/apply using an IAM role scoped to the target environment.
  4. Deploy Kubernetes manifests (if targeting EKS) with `kubectl` or `argo`.

Secrets (RDS credentials, S3 bucket policies, GitHub Actions secrets) should be stored in AWS Secrets Manager or encrypted GitHub secrets and injected through environment variables or IAM roles.

## Pipelines & automation

- Template workflow files live under `.github/workflows/` and can be copied/extended per environment.
- Terraform modules stamp out the VPC, S3 bucket, RDS instance, ECS cluster/service, and CloudWatch log groups. Branch-specific workspaces help keep prod/dev segregation.
- Helm or kustomize overlays under `k8s/` manage Prometheus/Grafana dashboards, service monitors, and log-forwarding sidecars.

As the platform scales, add pipeline stages for infrastructure tests, security scanning, and multi-region promotion.

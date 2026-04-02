# ImageCraft Resizer

A FastAPI microservice for GPU-free image resizing that connects storage (Amazon S3), metadata (Amazon RDS PostgreSQL), and distributed compute (ECS/Fargate + optional EKS) for production-ready delivery.

## Architecture

- **Storage:** Resized assets are uploaded to an S3 bucket defined in Terraform (`terraform` creates `imagecraft-resizer-assets`). Objects are namespaced by upload UUIDs so downstream services can replay or serve cached copies.
- **Metadata:** Each resize request inserts a record into Amazon RDS for PostgreSQL. The schema lives under `app/models/` and is created via SQLAlchemy during startup.
- **Compute:** ECS (Fargate) is the production deployment target, running the container behind an Application Load Balancer and auto-scaling groups. Kubernetes manifests in `k8s/` mirror that deployment for EKS-based environments and expose `/metrics` for Prometheus scraping.
- **Observability:** Prometheus metrics and `/healthz` healthchecks are built-in. Fluent Bit forwards container logs into CloudWatch (or an EFK stack) for centralized tracing.

## Structure

- `app/`: FastAPI application, services (resizing, S3, metadata), and configuration/metrics helpers.
- `docker/`: Runtime Dockerfile and Docker Compose helper for local development.
- `infra/`: README describing AWS/EKS/observability expectations for production readiness.
- `k8s/`: Kubernetes manifests for deployments, service wiring, autoscaling, ingress, monitoring, and log forwarding.
- `terraform/`: VPC, S3, RDS, ECS, EKS, and IAM resources that compose the live infrastructure.
- `scripts/`: Local helpers for running tests and bootstrapping the database schema.
- `tests/`: Async unit tests for the resizing helper.

## Getting started

1. Copy `.env.example` to `.env` and adjust credentials for Postgres and S3.
2. Create a virtual environment: `python -m venv .venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Run locally: `uvicorn app.main:app --reload`
5. Optional: after pointing `DATABASE_URL` to a live PostgreSQL, execute `scripts/bootstrap-db.sh` to create the metadata table before sending traffic.
6. Resize an image: POST to `/api/v1/resize` with `image`, `width`, and `height` as form fields (optionally inspect `/metrics`).

## Production delivery

1. Build and publish the Docker image to ECR (see `.github/workflows/ci.yml`).
2. Run `terraform -chdir=terraform init && terraform apply` to create S3, RDS, ECS, EKS, and IAM resources.
3. Deploy or update the Kubernetes manifests in `k8s/` within the desired cluster; the ECS service is driven directly by Terraform.
4. Monitor `/metrics` via Prometheus and route application logs through Fluent Bit/CloudWatch or the EFK stack as configured in `k8s/logging/`.

## Next steps

1. Secure credentials with AWS Secrets Manager and IAM roles attached to task/execution roles.
2. Expand Terraform modules with Terraform Cloud workspaces, remote state, and drift detection policies.
3. Hook Grafana dashboards or Amazon Managed Service for Prometheus alerts to `resize_latency_seconds`/`resize_requests_total`.

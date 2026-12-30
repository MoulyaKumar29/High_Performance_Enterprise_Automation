
# Deployment Guide
# High-Performance Enterprise Automation System

## 1. Introduction

This document explains the deployment process for the High-Performance Enterprise Automation System.

The project supports containerization, automated Docker image publishing and Kubernetes deployment testing.

Deployment technologies:

- Docker
- Docker Compose
- GitHub Actions
- GitHub Container Registry
- Kubernetes
- Kustomize
- Kind

## 2. Deployment Architecture

The deployment architecture contains:

1. FastAPI application
2. Redis service
3. SQLite database
4. Persistent storage
5. Docker containers
6. Kubernetes resources
7. GitHub Actions CI/CD pipeline

The application exposes port 8000.

## 3. Docker Configuration

The Docker configuration files are:

```text
docker/
    Dockerfile

.dockerignore
docker-compose.yml
```

### 3.1 Dockerfile

The Dockerfile defines the application container.

It performs the following operations:

- Uses the Python 3.15.3 slim base image.
- Configures the application working directory.
- Creates a non-root application user.
- Installs Python dependencies.
- Copies application source code.
- Exposes port 8000.
- Starts the FastAPI application using Uvicorn.

The container runs using application user ID 10001.

### 3.2 Build Docker Image

On a machine with Docker Engine installed, navigate to the project directory and execute:

```powershell
docker build -f docker/Dockerfile -t enterprise-automation:latest .
```

To list available images:

```powershell
docker images
```

## 4. Docker Compose Deployment

Docker Compose manages the API and Redis services.

Configuration file:

```text
docker-compose.yml
```

### 4.1 Services

The Compose configuration defines:

| Service | Purpose | Port |
|---|---|---|
| api | FastAPI application | 8000 |
| redis | Redis service | 6379 internally |

### 4.2 Persistent Volumes

The configuration defines three named volumes:

- automation_data
- application_logs
- redis_data

These volumes provide persistent storage for the database, logs and Redis data.

### 4.3 Start Services

Execute:

```powershell
docker compose up --build -d
```

### 4.4 Check Running Containers

```powershell
docker compose ps
```

### 4.5 View Application Logs

```powershell
docker compose logs api
```

### 4.6 View Redis Logs

```powershell
docker compose logs redis
```

### 4.7 Test Application

Open:

```text
http://localhost:8000/
```

Health check:

```text
http://localhost:8000/health
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 4.8 Stop Services

```powershell
docker compose down
```

Named volumes are retained when using this command.

To delete volumes, use `docker compose down -v` only when intentionally removing stored data.

## 5. GitHub Container Registry

The project publishes Docker images to GitHub Container Registry.

Registry:

```text
ghcr.io
```

Image name:

```text
ghcr.io/moulyakumar29/high-performance-enterprise-automation
```

Published tags include:

```text
latest
<commit-sha>
```

### Pull Docker Image

On a system with Docker installed:

```powershell
docker pull ghcr.io/moulyakumar29/high-performance-enterprise-automation:latest
```

The published package is available at:

https://github.com/users/MoulyaKumar29/packages/container/package/high-performance-enterprise-automation

## 6. GitHub Actions CI/CD

The project uses GitHub Actions to automate testing and deployment.

Workflow location:

```text
.github/workflows/docker-publish.yml
```

The workflow is triggered by:

- Pushes to the master branch.
- Manual workflow execution.

### 6.1 Job 1: Python Tests

The first job:

1. Checks out the repository.
2. Sets up Python 3.15.
3. Installs dependencies.
4. Runs Pytest.
5. Generates the code coverage report.

Command:

```bash
python -m pytest --cov=src --cov-report=term-missing
```

### 6.2 Job 2: Docker Build and Publish

The second job runs after successful Python tests.

Operations:

1. Checks out the repository.
2. Configures Docker Buildx.
3. Authenticates with GitHub Container Registry.
4. Builds the Docker image.
5. Publishes the image to GHCR.

The GitHub Actions secret `GITHUB_TOKEN` is used for registry authentication.

### 6.3 Job 3: Kubernetes Deployment and Testing

The third job runs after successful Docker publishing.

Operations:

1. Creates a temporary Kubernetes cluster using Kind.
2. Installs a persistent storage provisioner.
3. Deploys the Kubernetes manifests.
4. Waits for API and Redis deployments.
5. Verifies persistent storage claims.
6. Tests the API health endpoint.
7. Displays Kubernetes resources.

### 6.4 View Workflow Results

Open:

https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation/actions

Select a workflow run to inspect the execution status and job logs.

### 6.5 CI/CD Pipeline Flow

```text
Developer Pushes Code
        |
        v
GitHub Repository
        |
        v
Python Tests
        |
        v
Docker Build
        |
        v
Publish Image to GHCR
        |
        v
Create Temporary Kind Cluster
        |
        v
Deploy FastAPI and Redis
        |
        v
Verify Persistent Storage
        |
        v
Test API Health
        |
        v
CI Pipeline Complete
```

## 7. Kubernetes Deployment

The Kubernetes configuration files are stored in:

```text
kubernetes/
    api-deployment.yaml
    redis-deployment.yaml
    kustomization.yaml
```

### 7.1 API Deployment

The API deployment configuration includes:

- FastAPI container
- One application replica
- Container port 8000
- Non-root execution
- CPU and memory requests
- CPU and memory limits
- Readiness probe
- Liveness probe
- Persistent SQLite storage

### 7.2 Redis Deployment

Redis provides the caching service configuration.

The Redis deployment includes:

- Redis 7 Alpine image
- Container port 6379
- Persistent storage
- Readiness probe
- Liveness probe
- Resource requests and limits

### 7.3 Kubernetes Services

Two ClusterIP services are configured:

- automation-api
- redis

They allow internal communication between the application and Redis.

### 7.4 Persistent Storage

The Kubernetes configuration defines two PersistentVolumeClaims:

- automation-data
- redis-data

Each requests 1 GiB of storage.

A compatible persistent volume provisioner and StorageClass are required.

### 7.5 Validate Kubernetes Configuration

First, verify that kubectl is available:

```powershell
kubectl version --client
```

Render the complete Kubernetes configuration:

```powershell
kubectl kustomize .\kubernetes
```

### 7.6 Deploy to an Existing Kubernetes Cluster

Check the configured context:

```powershell
kubectl config get-contexts
```

Select the intended cluster context if necessary.

Apply the resources:

```powershell
kubectl apply -k .\kubernetes
```

### 7.7 Verify Deployments

```powershell
kubectl get deployments
```

Check pods:

```powershell
kubectl get pods
```

Check services:

```powershell
kubectl get services
```

Check persistent storage:

```powershell
kubectl get pvc
```

### 7.8 Check API Health

Forward the API service port:

```powershell
kubectl port-forward service/automation-api 8000:8000
```

Open another terminal or browser and access:

```text
http://localhost:8000/health
```

### 7.9 Remove Kubernetes Resources

To remove the deployed resources:

```powershell
kubectl delete -k .\kubernetes
```

Important: This also deletes the PersistentVolumeClaims. Depending on the storage provisioner's reclaim policy, stored data may be deleted. Back up important database data before cleanup.

## 8. Deployment Environment

The application uses environment variables for configuration.

Important settings:

```env
ENVIRONMENT=production
DEBUG=false
DATABASE_URL=sqlite+aiosqlite:////app/data/automation.db
REDIS_HOST=redis
REDIS_PORT=6379
MAX_WORKERS=4
```

The actual deployment configuration is maintained in the Docker Compose and Kubernetes manifests.

## 9. Deployment Security

The project implements the following security measures:

- Non-root Docker application user.
- Kubernetes non-root security context.
- Environment-based configuration.
- Exclusion of `.env` from Git.
- Container resource limits.
- GitHub Actions token-based registry authentication.

Additional production measures are required before public production hosting:

- Redis authentication and TLS.
- Secrets management.
- Network policies.
- HTTPS and ingress configuration.
- Database backup and recovery.
- Monitoring and alerting.

## 10. Troubleshooting

### Docker Command Not Found

Verify Docker Engine is installed and running on the machine executing the command.

### Docker Image Pull Failure

Check the image name and GHCR package visibility.

### Kubernetes Cluster Connection Failure

Run:

```powershell
kubectl config get-contexts
```

Ensure a valid Kubernetes cluster is configured.

### PersistentVolumeClaim Pending

Check the available storage classes:

```powershell
kubectl get storageclass
```

Verify that the cluster has a compatible storage provisioner.

### Pod Startup Failure

Check pod details:

```powershell
kubectl describe pods
```

View application logs:

```powershell
kubectl logs deployment/automation-api
```

### API Health Check Failure

Verify the deployment and service:

```powershell
kubectl get pods,services
```

Inspect application logs and readiness probe results.

### GitHub Actions Failure

Open the GitHub Actions tab and inspect the failed job's logs.

## 11. Deployment Verification

The project has successfully completed its recorded GitHub Actions pipeline.

The latest successful recorded run included:

- Python automated tests.
- Docker image building and publishing.
- Temporary Kubernetes deployment using Kind.
- Persistent storage verification.
- API health testing.

This validates the CI deployment workflow.

It does not represent a permanent public Kubernetes deployment.

## 12. Conclusion

The High-Performance Enterprise Automation System integrates application development, automated testing, Docker containerization, image publishing and Kubernetes deployment testing.

The deployment architecture demonstrates modern software engineering and DevOps practices using Python, Docker, Kubernetes and GitHub Actions.

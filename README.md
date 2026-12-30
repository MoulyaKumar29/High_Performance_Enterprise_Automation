# High-Performance Enterprise Automation System

**A scalable Python-based enterprise automation application featuring asynchronous APIs, concurrent processing, database optimization, Docker containerization and Kubernetes deployment automation.**

[![Python](https://img.shields.io/badge/Python-3.15.3-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED)](https://www.docker.com/)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-Deployment-326CE5)](https://kubernetes.io/)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF)](https://github.com/features/actions)

## 1. Project Overview

The **High-Performance Enterprise Automation System** is a modular Python application developed to demonstrate enterprise application development, performance optimization and modern DevOps practices.

The application uses FastAPI for REST API development, SQLAlchemy for asynchronous database operations, and specialized worker components for concurrent and parallel processing.

The project also incorporates database indexing, query optimization, automated testing, Docker containerization and Kubernetes deployment testing.

**Specialization:** Enterprise Automation System

## 2. Project Objectives

- Develop a modular and scalable Python application.
- Implement asynchronous REST APIs.
- Explore concurrent and parallel processing.
- Optimize database queries using indexing and pagination.
- Implement performance monitoring and profiling.
- Automate software testing.
- Containerize the application using Docker.
- Automate CI/CD using GitHub Actions.
- Validate Kubernetes deployment using Kind.

## 3. Key Features

### Backend Development
- FastAPI REST API.
- Task management CRUD operations.
- Pydantic request and response validation.
- Asynchronous SQLAlchemy database operations.
- SQLite database integration.

### Performance Optimization
- Multithreading.
- Multiprocessing.
- Asyncio-based execution.
- Semaphore-based concurrency control.
- Database indexing.
- Query optimization and pagination.
- Performance profiling.

### Monitoring and Reliability
- Application logging.
- Log rotation.
- Exception handling.
- System monitoring using psutil.
- Health check endpoint.
- Application configuration validation.

### DevOps and Deployment
- Dockerfile and Docker Compose configuration.
- Non-root container execution.
- GitHub Container Registry publishing.
- GitHub Actions CI/CD pipeline.
- Kubernetes Deployment and Service resources.
- PersistentVolumeClaims.
- Kustomize configuration.
- Automated Kubernetes testing using Kind.

## 4. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.15.3 |
| Backend Framework | FastAPI |
| ASGI Server | Uvicorn |
| Database | SQLite |
| ORM | SQLAlchemy |
| Database Driver | aiosqlite |
| Validation | Pydantic |
| Caching | Redis configuration and components |
| HTTP Clients | aiohttp, httpx |
| System Monitoring | psutil |
| Scheduling | APScheduler |
| Testing | Pytest, pytest-asyncio, pytest-cov |
| Load Testing | Locust |
| Containerization | Docker |
| Container Orchestration | Kubernetes |
| Kubernetes Packaging | Kustomize |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry |

## 5. Project Architecture

The project follows a modular architecture that separates API handling, business logic, database operations, caching, monitoring and background processing.

```text
High_Performance_Enterprise_Automation/
â”‚
â”œâ”€â”€ .github/
â”‚   â””â”€â”€ workflows/
â”‚       â””â”€â”€ docker-publish.yml
â”‚
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ api/
â”‚   â”‚   â”œâ”€â”€ main.py
â”‚   â”‚   â”œâ”€â”€ tasks.py
â”‚   â”‚   â””â”€â”€ schemas.py
â”‚   â”‚
â”‚   â”œâ”€â”€ cache/
â”‚   â”œâ”€â”€ database/
â”‚   â”œâ”€â”€ models/
â”‚   â”œâ”€â”€ monitoring/
â”‚   â”œâ”€â”€ services/
â”‚   â”œâ”€â”€ utils/
â”‚   â””â”€â”€ workers/
â”‚
â”œâ”€â”€ tests/
â”œâ”€â”€ docs/
â”œâ”€â”€ docker/
â”‚   â””â”€â”€ Dockerfile
â”‚
â”œâ”€â”€ kubernetes/
â”‚   â”œâ”€â”€ api-deployment.yaml
â”‚   â”œâ”€â”€ redis-deployment.yaml
â”‚   â””â”€â”€ kustomization.yaml
â”‚
â”œâ”€â”€ architecture/
â”œâ”€â”€ performance/
â”œâ”€â”€ monitoring/
â”œâ”€â”€ scripts/
â”œâ”€â”€ screenshots/
â”‚
â”œâ”€â”€ .dockerignore
â”œâ”€â”€ .env.example
â”œâ”€â”€ docker-compose.yml
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ pytest.ini
â””â”€â”€ README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.15.3
- Git
- pip
- Visual Studio Code (recommended)

Docker Engine is required for local Docker execution.

### Step 1: Clone the Repository

```bash
git clone https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation.git
```

### Step 2: Navigate to Project Directory

```bash
cd High_Performance_Enterprise_Automation
```

### Step 3: Create Virtual Environment

```bash
py -m venv venv
```

### Step 4: Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

### Step 6: Configure Environment

```powershell
Copy-Item .env.example .env
```

Update the environment variables according to your local configuration.

Never commit your actual `.env` file or private credentials.

## 7. Running the Application

Start the FastAPI application:

```bash
py -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

Application URL:

http://127.0.0.1:8000

### Application Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message |
| GET | `/health` | Application health check |
| POST | `/tasks/` | Create task |
| GET | `/tasks/` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve task by ID |
| PUT | `/tasks/{task_id}` | Update task |
| DELETE | `/tasks/{task_id}` | Delete task |

### Interactive API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

## 8. Performance Optimization

The project explores different execution approaches to understand their performance characteristics.

### Sequential vs Concurrent Execution

One recorded experiment produced:

| Execution Method | Time |
|---|---:|
| Sequential | 6.01 seconds |
| Concurrent | 3.00 seconds |

Observed execution-time reduction: approximately 50.1%.

### Large Workload Comparison

| Execution Method | Time |
|---|---:|
| Sequential | 13.80 seconds |
| Parallel | 5.55 seconds |

Observed execution-time reduction: approximately 59.8%.

### Semaphore-Based Concurrency

A recorded semaphore experiment used a maximum concurrency of three tasks and completed in 8.03 seconds.

### Database Optimization

Database optimization includes:

- Indexing frequently queried columns.
- Query execution plan inspection.
- Pagination.
- Efficient asynchronous database access.

Recorded database indexes:

- `ix_tasks_status`
- `ix_tasks_created_at`
- `ix_tasks_id`

The benchmark results represent individual development experiments, not universal performance guarantees.

## 9. Automated Testing

The project uses Pytest for automated testing.

Run the complete test suite:

```bash
py -m pytest -v
```

Generate a code coverage report:

```bash
py -m pytest --cov=src --cov-report=term-missing
```

The repository's GitHub Actions workflow also executes automated tests before building and publishing the Docker image.

Consult the latest test run for the actual test count and coverage.

## 10. Docker Deployment

The project includes:

- `docker/Dockerfile`
- `docker-compose.yml`
- `.dockerignore`

Build and start the application:

```bash
docker compose up --build
```

Run in the background:

```bash
docker compose up -d --build
```

Check running services:

```bash
docker compose ps
```

Stop services:

```bash
docker compose down
```

The Compose configuration defines FastAPI and Redis services, along with persistent storage volumes for the database, logs and Redis data.

## 11. Published Docker Image

The application image is published to GitHub Container Registry.

**Image:**

```text
ghcr.io/moulyakumar29/high-performance-enterprise-automation:latest
```

View the published package:

[GitHub Container Registry Package](https://github.com/users/MoulyaKumar29/packages/container/package/high-performance-enterprise-automation)

## 12. Kubernetes Deployment

Kubernetes manifests are available in the `kubernetes/` directory.

The configuration includes:

- FastAPI Deployment.
- FastAPI ClusterIP Service.
- Redis Deployment.
- Redis ClusterIP Service.
- PersistentVolumeClaims.
- Resource requests and limits.
- Readiness and liveness probes.
- Non-root application execution.
- Kustomize resource management.

Render the Kubernetes manifests:

```bash
kubectl kustomize ./kubernetes
```

Deploy to a configured Kubernetes cluster:

```bash
kubectl apply -k ./kubernetes
```

Inspect resources:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get pvc
```

The repository's CI/CD pipeline uses Kind to create a temporary Kubernetes cluster and validate deployment, storage and API health.

This is automated deployment testing, not permanent production hosting.

## 13. CI/CD Pipeline

GitHub Actions automates three stages.

```text
       Code Push to GitHub
                â”‚
                â–¼
        Python Test Job
                â”‚
                â–¼
       Docker Build and Push
                â”‚
                â–¼
       Create Kind Cluster
                â”‚
                â–¼
       Deploy API and Redis
                â”‚
                â–¼
       Verify Persistent Storage
                â”‚
                â–¼
        Test API Health
                â”‚
                â–¼
          Pipeline Complete
```

### Job 1: Python Tests

- Checks out source code.
- Sets up Python.
- Installs dependencies.
- Executes automated tests.

### Job 2: Docker Build and Publish

- Configures Docker Buildx.
- Authenticates with GitHub Container Registry.
- Builds the application image.
- Publishes the image with `latest` and commit-specific tags.

### Job 3: Kubernetes Deployment and Testing

- Creates a temporary Kind cluster.
- Configures persistent storage.
- Deploys FastAPI and Redis.
- Checks deployment readiness.
- Verifies PersistentVolumeClaims.
- Tests the API health endpoint.

Workflow file:

`.github/workflows/docker-publish.yml`

[View GitHub Actions](https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation/actions)

## 14. Monitoring and Logging

The application contains a monitoring module and uses psutil for system monitoring.

The project also includes:

- Application logging.
- Log rotation.
- Exception handling.
- Health check endpoints.
- Performance profiling.

The `/health` endpoint provides an application-level health response.

The current project does not include a complete Prometheus and Grafana monitoring stack.

## 15. Scalability Considerations

The application uses modular components to support future scalability improvements.

Potential scalability enhancements include:

- Increasing API replicas when using a production-ready shared database.
- Introducing managed relational database services.
- Redis-based distributed caching.
- Distributed background task processing.
- Kubernetes autoscaling.
- Load balancing and ingress.
- Centralized logging and monitoring.
- Performance testing under different workloads.

**Current design considerations:**

- SQLite is suitable for development and controlled workloads but has limitations for high-concurrency multi-replica production deployments.
- The current Kubernetes API deployment uses one replica.
- Production deployment requires secure Redis configuration, managed secrets, database backups and appropriate network security.

## 16. Documentation

Complete project documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| architecture.md | System architecture |
| installation.md | Setup and installation |
| user_manual.md | User instructions |
| configuration.md | Application configuration |
| api_documentation.md | REST API reference |
| deployment.md | Docker and Kubernetes deployment |
| troubleshooting.md | Common issues and solutions |
| performance_report.md | Performance experiments and optimization |

[View Complete Documentation](https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation/tree/master/docs)


## 17. Screenshots

### 17.1 FastAPI Swagger UI

Interactive API documentation showing the Task Management endpoints.

![FastAPI Swagger UI](screenshots/swagger-api.png)

### 17.2 API Health Check

Successful response from the application health endpoint.

![API Health Check](screenshots/api-health.png)

### 17.3 GitHub Actions CI/CD Pipeline

Successful execution of all three automated jobs:
- Python Tests
- Docker Build and Publish
- Kubernetes Deployment and Testing

![GitHub Actions Success](screenshots/github-actions-success.png)

### 17.4 Docker Image Published on GHCR

Published Docker image available through GitHub Container Registry.

![Docker Package](screenshots/docker-package.png)


## 18. Future Enhancements

- Prometheus and Grafana monitoring.
- Advanced Redis integration.
- Distributed database architecture.
- Advanced load testing.
- Kubernetes autoscaling.
- Production cloud deployment.
- Centralized logging.
- Automated performance regression testing.

## 19. Conclusion

The High-Performance Enterprise Automation System demonstrates practical implementation of modern Python development and DevOps concepts.

It combines asynchronous APIs, concurrency, database optimization, automated testing, Docker containerization, CI/CD automation and Kubernetes deployment testing in one integrated project.

The project provides hands-on experience in building, testing and deploying an enterprise-oriented Python application.

## 20. Repository

**GitHub Repository:**

https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation

**Developer:** Moulya T K

**Specialization:** Enterprise Automation System

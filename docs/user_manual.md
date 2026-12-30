
# User Manual
# High-Performance Enterprise Automation System

## 1. Introduction

The High-Performance Enterprise Automation System is a Python-based application designed to automate enterprise tasks through REST APIs, asynchronous database operations, caching and performance optimization.

This manual explains how to start, use, monitor and troubleshoot the application.

## 2. Application Overview

The application provides the following components:

- FastAPI REST API
- Task Management CRUD operations
- Asynchronous database operations
- Database optimization
- Cache management
- Performance monitoring
- Application logging
- Exception handling
- Background worker components
- Docker deployment
- Kubernetes deployment configuration

## 3. Starting the Application

### Step 1: Open the Project

Open the project directory in Visual Studio Code.

### Step 2: Activate Virtual Environment

Open PowerShell and execute:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Start FastAPI

Run:

```powershell
py -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

Wait until the application starts successfully.

## 4. Accessing the Application

Open a browser and use these addresses.

### Application Home

http://127.0.0.1:8000/

Displays the application welcome message and running status.

### Health Check

http://127.0.0.1:8000/health

Checks whether the application is responding.

Expected response:

```json
{
  "status": "healthy",
  "application": "High Performance Enterprise Automation"
}
```

### Interactive API Documentation

http://127.0.0.1:8000/docs

Opens the FastAPI Swagger interface.

This interface allows users to explore available API endpoints and execute API requests.

## 5. Task Management Operations

The application includes task management CRUD APIs.

CRUD represents:

- Create
- Read
- Update
- Delete

### Step 1: Open API Documentation

Navigate to:

http://127.0.0.1:8000/docs

### Step 2: Find Task Management Endpoints

Locate the available task management operations.

### Step 3: Execute API Requests

1. Select the required endpoint.
2. Click Try it out.
3. Enter the required request data.
4. Click Execute.
5. Review the response and HTTP status code.

Use the request schemas displayed in Swagger.

Note: Exact endpoint paths and request fields are defined by the application's API implementation.

## 6. Database Operations

The application uses SQLAlchemy asynchronous database operations.

The default database configuration is:

```text
sqlite+aiosqlite:///./automation.db
```

Database operations include:

- Creating database tables
- Managing task records
- Executing database queries
- Optimizing queries
- Using database indexes

The database tables are initialized when the FastAPI application starts.

## 7. Cache Management

The project contains cache management components.

Caching helps applications reduce repeated data retrieval and improve performance.

The project also provides Redis configuration for containerized deployment.

Redis connection settings:

```text
REDIS_HOST=localhost
REDIS_PORT=6379
```

In Docker Compose and Kubernetes deployments, the Redis service hostname is configured as `redis`.

## 8. Monitoring and Logging

The application includes monitoring and logging components.

Logging helps developers track application activities and errors.

Monitoring features include:

- Application logging
- Log rotation
- Exception handling
- Error reporting
- System monitoring
- Performance profiling

Check the project's monitoring and logs directories when investigating application issues.

## 9. Performance Optimization

The project includes performance-related implementations.

These include:

- Multithreading
- Multiprocessing
- Asynchronous programming
- Semaphore-based concurrency
- Database indexing
- Query optimization
- Performance profiling

Developers can compare execution times to understand the impact of different optimization techniques.

## 10. Running Automated Tests

The project uses Pytest for automated testing.

Open a PowerShell terminal and run:

```powershell
py -m pytest -v
```

To generate a coverage report:

```powershell
py -m pytest --cov=src --cov-report=term-missing
```

The latest recorded complete local test results were:

- Total tests: 56
- Passed: 56
- Failed: 0
- Code coverage: 82%

Run the tests again to obtain the latest results after future changes.

## 11. Docker Operations

The project includes Docker configuration.

Files:

```text
docker/
    Dockerfile

docker-compose.yml
.dockerignore
```

Docker must be available on the machine where these commands are executed.

### Start Application Services

```powershell
docker compose up --build
```

### Run Services in Background

```powershell
docker compose up -d --build
```

### View Running Containers

```powershell
docker compose ps
```

### View Application Logs

```powershell
docker compose logs api
```

### Stop Services

```powershell
docker compose down
```

The Compose configuration includes FastAPI, Redis and persistent storage volumes.

## 12. Kubernetes Operations

The project provides Kubernetes deployment configurations.

Directory structure:

```text
kubernetes/
    api-deployment.yaml
    redis-deployment.yaml
    kustomization.yaml
```

A working Kubernetes cluster is required.

### Render Kubernetes Configuration

```powershell
kubectl kustomize .\kubernetes
```

### Deploy Application

```powershell
kubectl apply -k kubernetes
```

### Check Deployments

```powershell
kubectl get deployments
```

### Check Pods

```powershell
kubectl get pods
```

### Check Services

```powershell
kubectl get services
```

### Check Persistent Storage

```powershell
kubectl get pvc
```

### Remove Application Resources

```powershell
kubectl delete -k kubernetes
```

Important: Kubernetes manifests have been validated and tested through a temporary Kind cluster in GitHub Actions. This does not mean a permanent Kubernetes cluster is currently running.

## 13. GitHub Actions CI/CD

The project uses GitHub Actions to automate testing and deployment validation.

Workflow file:

```text
.github/workflows/docker-publish.yml
```

The workflow contains three jobs:

1. Python Tests
2. Docker Build and Publish
3. Kubernetes Deployment and Testing

### View Workflow Results

Open the GitHub repository:

https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation

Select the Actions tab.

Open the latest workflow run to inspect its status and logs.

## 14. Docker Image Information

The application Docker image is published through GitHub Container Registry.

Image name:

```text
ghcr.io/moulyakumar29/high-performance-enterprise-automation:latest
```

The image is available through the project's public GitHub Container Registry package.

## 15. Troubleshooting

### Problem 1: Application Does Not Start

Check whether the virtual environment is activated.

Verify dependencies:

```powershell
py -m pip install -r requirements.txt
```

### Problem 2: Port 8000 Is Already in Use

Start the application on another port:

```powershell
py -m uvicorn src.api.main:app --reload --port 8001
```

### Problem 3: Database Connection Error

Check the DATABASE_URL environment variable.

Verify the database configuration in:

```text
src/config.py
```

### Problem 4: Configuration Validation Error

Check the environment variables in `.env`.

Verify the allowed environment values and configuration settings.

### Problem 5: Docker Command Not Found

Docker Engine and Docker Compose must be installed and running on the system executing Docker commands.

### Problem 6: Kubernetes Connection Error

Check whether a Kubernetes cluster is configured:

```powershell
kubectl config get-contexts
```

Verify the correct cluster context before deployment.

### Problem 7: GitHub Actions Failure

Open the Actions tab in GitHub.

Select the failed workflow and inspect the job logs to identify the issue.

## 16. Security Best Practices

- Never publish passwords or API keys.
- Keep the actual `.env` file out of Git.
- Use `.env.example` as a configuration template.
- Run containers with non-root users.
- Protect sensitive environment variables.
- Use secure credentials for production deployments.
- Enable appropriate Redis authentication and network protection before production use.

## 17. Stopping the Application

If FastAPI is running in the terminal, press:

```text
Ctrl + C
```

For Docker Compose deployments:

```powershell
docker compose down
```

For Kubernetes deployments:

```powershell
kubectl delete -k kubernetes
```

## 18. Project Repository

GitHub Repository:

https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation

## 19. Conclusion

This manual provides the basic instructions required to operate and maintain the High-Performance Enterprise Automation System.

It covers application execution, API usage, database operations, testing, monitoring, Docker, Kubernetes and CI/CD workflows.

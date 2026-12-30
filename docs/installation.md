
# Installation Guide

## 1. Project Overview

High-Performance Enterprise Automation System is a Python-based application built using FastAPI, asynchronous database operations, caching and performance optimization.

This guide explains how to download, install, configure and run the project.

## 2. Prerequisites

Install the following software:

- Python 3.15.3
- Git
- Visual Studio Code (recommended)
- pip package manager

## 3. Clone the Repository

Open PowerShell and run:

```powershell
git clone https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation.git
```

Navigate into the project:

```powershell
cd High_Performance_Enterprise_Automation
```

## 4. Create a Virtual Environment

Create a Python virtual environment:

```powershell
py -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
.\venv\Scripts\Activate.ps1
```

## 5. Install Dependencies

Upgrade pip:

```powershell
py -m pip install --upgrade pip
```

Install project dependencies:

```powershell
py -m pip install -r requirements.txt
```

## 6. Configure Environment Variables

Create a local environment configuration file:

```powershell
Copy-Item .env.example .env
```

The application configuration includes:

- APP_NAME
- APP_VERSION
- ENVIRONMENT
- DEBUG
- DATABASE_URL
- REDIS_HOST
- REDIS_PORT
- MAX_WORKERS

Modify `.env` according to your local environment.

Important: Never commit the actual `.env` file to GitHub.

## 7. Run the Application

Start the FastAPI application:

```powershell
py -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

The application will be available at:

http://127.0.0.1:8000

## 8. Access API Documentation

Open the following URLs in your browser:

Application:

http://127.0.0.1:8000

Health Check:

http://127.0.0.1:8000/health

Interactive API Documentation:

http://127.0.0.1:8000/docs

## 9. Run Automated Tests

Open another terminal, activate the virtual environment and run:

```powershell
py -m pytest -v
```

To generate a code coverage report:

```powershell
py -m pytest --cov=src --cov-report=term-missing
```

## 10. Docker Deployment

The project includes:

- docker/Dockerfile
- docker-compose.yml
- .dockerignore

Docker deployment requires Docker Engine and Docker Compose.

To start the services on a compatible Docker host:

```powershell
docker compose up --build
```

To stop the services:

```powershell
docker compose down
```

## 11. Kubernetes Deployment

Kubernetes manifests are available in:

```text
kubernetes/
```

The directory includes:

- api-deployment.yaml
- redis-deployment.yaml
- kustomization.yaml

To render the Kubernetes configuration:

```powershell
kubectl kustomize .\kubernetes
```

To deploy to an already configured Kubernetes cluster:

```powershell
kubectl apply -k kubernetes
```

To inspect deployments:

```powershell
kubectl get deployments
```

To inspect services:

```powershell
kubectl get services
```

A working Kubernetes cluster and persistent storage provisioner are required for deployment.

## 12. CI/CD Pipeline

The project uses GitHub Actions for:

1. Automated Python testing.
2. Docker image building.
3. Docker image publishing to GitHub Container Registry.
4. Temporary Kubernetes deployment testing using Kind.

Workflow location:

```text
.github/workflows/docker-publish.yml
```

## 13. Troubleshooting

### Python command not found

Try:

```powershell
py --version
```

### Dependency installation problems

Try:

```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

### Application port already in use

Run the application on another port:

```powershell
py -m uvicorn src.api.main:app --reload --port 8001
```

### Database connection problems

Verify the DATABASE_URL setting in `.env`.

### GitHub Actions failures

Open the Actions tab in your GitHub repository and inspect the failed workflow job.

### Kubernetes connection problems

Check the active Kubernetes context:

```powershell
kubectl config get-contexts
```

## 14. Conclusion

This installation guide provides the steps required to configure and run the High-Performance Enterprise Automation System.

For further information, refer to the architecture, configuration, API and deployment documentation.

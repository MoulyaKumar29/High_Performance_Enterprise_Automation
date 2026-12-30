
# Troubleshooting Guide
# High-Performance Enterprise Automation System

## 1. Introduction

This guide explains common errors and troubleshooting procedures for the High-Performance Enterprise Automation System.

It covers Python installation, dependencies, API execution, database operations, testing, Docker, Kubernetes and GitHub Actions.

## 2. Python Environment Problems

### 2.1 Python Command Not Found

**Problem:**

PowerShell cannot recognize the `python` command.

**Solution:**

Check Python installation:

```powershell
py --version
```

Use the Python launcher instead:

```powershell
py -m pip --version
```

### 2.2 Virtual Environment Activation Error

**Problem:**

PowerShell blocks virtual environment activation because script execution is restricted.

**Solution:**

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate:

```powershell
.\venv\Scripts\Activate.ps1
```

This changes the execution policy only for the current PowerShell process.

### 2.3 Missing Python Packages

**Problem:**

An error reports that a Python module cannot be imported.

**Solution:**

Activate the virtual environment and run:

```powershell
py -m pip install -r requirements.txt
```

Verify installed packages:

```powershell
py -m pip list
```

## 3. Application Startup Problems

### 3.1 FastAPI Application Does Not Start

**Problem:**

The FastAPI application fails to start.

**Solution:**

Verify the project directory and virtual environment.

Run:

```powershell
py -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```

Check the terminal output for missing dependencies, invalid configuration or database errors.

### 3.2 Port Already in Use

**Problem:**

Port 8000 is already being used by another application.

**Solution:**

Start FastAPI on another port:

```powershell
py -m uvicorn src.api.main:app --reload --port 8001
```

Open:

```text
http://127.0.0.1:8001
```

### 3.3 API Health Check Failure

**Problem:**

The health endpoint does not return a successful response.

**Solution:**

Verify that the application is running.

Open:

```text
http://127.0.0.1:8000/health
```

Check the application terminal for startup errors.

## 4. API Problems

### 4.1 HTTP 404 - Task Not Found

**Problem:**

The requested task does not exist.

**Solution:**

Use the GET `/tasks/` endpoint to retrieve available tasks.

Verify that the requested task ID exists before updating or deleting it.

### 4.2 HTTP 422 - Validation Error

**Problem:**

The API rejects the submitted request data.

**Solution:**

Check the request body against the Pydantic schemas.

For task creation, the `name` field is required.

Example:

```json
{
  "name": "Complete Python Project",
  "description": "Finish project documentation"
}
```

For task updates, check that supplied field values use the expected types.

### 4.3 API Documentation Not Opening

**Problem:**

The Swagger documentation page does not load.

**Solution:**

Start the FastAPI application and open:

```text
http://127.0.0.1:8000/docs
```

## 5. Database Problems

### 5.1 Database Connection Error

**Problem:**

The application cannot connect to the configured database.

**Solution:**

Check the DATABASE_URL setting.

Default SQLite configuration:

```env
DATABASE_URL=sqlite+aiosqlite:///./automation.db
```

For the containerized application:

```env
DATABASE_URL=sqlite+aiosqlite:////app/data/automation.db
```

Verify that the database directory exists and the application has write permissions.

### 5.2 Database Table Not Found

**Problem:**

A query reports that the required database table does not exist.

**Solution:**

Check database model registration and table initialization.

The application creates database tables during FastAPI startup through the application lifespan function.

Inspect:

```text
src/database/db.py
src/models/task.py
src/api/main.py
```

Restart the application and review any database initialization errors.

### 5.3 Database Persistence Problems

**Problem:**

Database data is unavailable after replacing a container.

**Solution:**

Verify that persistent storage is configured.

Docker Compose uses the `automation_data` named volume.

Kubernetes uses the `automation-data` PersistentVolumeClaim.

Do not remove persistent volumes unless you intend to remove their stored data.

## 6. Redis Problems

### 6.1 Redis Connection Failure

**Problem:**

The application cannot reach its Redis service.

**Solution:**

Check the Redis configuration:

```env
REDIS_HOST=localhost
REDIS_PORT=6379
```

For Docker Compose and Kubernetes:

```env
REDIS_HOST=redis
REDIS_PORT=6379
```

Verify that the Redis service is running.

Docker Compose:

```powershell
docker compose ps
```

Kubernetes:

```powershell
kubectl get pods
kubectl get services
```

Note: Redis connection settings alone do not guarantee that every application component uses Redis. Check the corresponding cache implementation.

## 7. Configuration Problems

### 7.1 Invalid Environment Value

**Problem:**

Pydantic rejects an environment configuration value.

**Solution:**

Verify the ENVIRONMENT setting.

Supported values:

```text
development
testing
production
```

### 7.2 Production Debug Validation Error

**Problem:**

The application rejects production configuration because DEBUG is enabled.

**Solution:**

Set:

```env
ENVIRONMENT=production
DEBUG=False
```

### 7.3 Invalid Worker Count

**Problem:**

Configuration validation rejects MAX_WORKERS.

**Solution:**

Use a positive integer:

```env
MAX_WORKERS=4
```

### 7.4 Invalid Redis Port

**Problem:**

The Redis port value fails validation.

**Solution:**

Set REDIS_PORT to a valid integer between 1 and 65535.

Example:

```env
REDIS_PORT=6379
```

## 8. Testing Problems

### 8.1 Pytest Command Not Found

**Problem:**

PowerShell cannot find pytest.

**Solution:**

Activate the virtual environment and install dependencies:

```powershell
py -m pip install -r requirements.txt
```

Run Pytest through Python:

```powershell
py -m pytest -v
```

### 8.2 Test Failure

**Problem:**

One or more automated tests fail.

**Solution:**

Run the failed test module separately:

```powershell
py -m pytest tests/test_api.py -v
```

Replace the module name with the failing test file.

Read the complete traceback and inspect the failing function.

### 8.3 Code Coverage Below Target

**Problem:**

Code coverage is below the expected target.

**Solution:**

Generate a detailed coverage report:

```powershell
py -m pytest --cov=src --cov-report=term-missing
```

Use the Missing column to identify lines that need additional tests.

## 9. Docker Problems

### 9.1 Docker Command Not Found

**Problem:**

PowerShell cannot recognize the Docker command.

**Solution:**

Verify whether Docker Engine and Docker CLI are installed.

On Windows, Docker Desktop is one available way to provide these components.

For this project's CI workflow, GitHub Actions builds the Docker image remotely, so local Docker installation is not required.

### 9.2 Docker Image Build Failure

**Problem:**

The Docker build fails.

**Solution:**

Check:

- Dockerfile location.
- Python base image availability.
- requirements.txt.
- Application source folder.
- Build logs.

Verify that the Dockerfile exists at:

```text
docker/Dockerfile
```

### 9.3 Docker Image Pull Failure

**Problem:**

The Docker image cannot be downloaded.

**Solution:**

Check the image name:

```text
ghcr.io/moulyakumar29/high-performance-enterprise-automation:latest
```

Verify package visibility and registry authentication.

### 9.4 Docker Compose Service Failure

**Problem:**

One or more Docker Compose services fail.

**Solution:**

Inspect service status:

```powershell
docker compose ps
```

View logs:

```powershell
docker compose logs
```

Check the application and Redis configuration.

## 10. Kubernetes Problems

### 10.1 Kubernetes Cluster Connection Failure

**Problem:**

kubectl reports that it cannot connect to localhost:8080.

**Solution:**

Check configured Kubernetes contexts:

```powershell
kubectl config get-contexts
```

An empty context list means no cluster is configured in the current kubeconfig.

Connect to a working Kubernetes cluster before applying deployment manifests.

### 10.2 YAML Configuration Error

**Problem:**

A Kubernetes configuration cannot be parsed.

**Solution:**

Validate the YAML using PyYAML:

```powershell
@'
from pathlib import Path
import yaml

for file in Path("kubernetes").glob("*.yaml"):
    with file.open(encoding="utf-8-sig") as stream:
        list(yaml.safe_load_all(stream))
    print(file.name, "PASSED")
'@ | .\venv\Scripts\python.exe -
```

Render the combined manifests:

```powershell
kubectl kustomize .\kubernetes
```

### 10.3 Pod Not Starting

**Problem:**

A Kubernetes pod enters Pending, CrashLoopBackOff or another error state.

**Solution:**

Check pod status:

```powershell
kubectl get pods
```

Inspect pod details:

```powershell
kubectl describe pods
```

View application logs:

```powershell
kubectl logs deployment/automation-api
```

### 10.4 PersistentVolumeClaim Pending

**Problem:**

A PersistentVolumeClaim remains Pending.

**Solution:**

Check available storage classes:

```powershell
kubectl get storageclass
```

Check persistent volume claims:

```powershell
kubectl get pvc
```

Verify that the cluster has a compatible storage provisioner.

### 10.5 Kubernetes Health Check Failure

**Problem:**

The API fails its readiness or liveness probe.

**Solution:**

Verify the API health endpoint and application logs.

The configured health endpoint is:

```text
/health
```

Check service and pod status before changing probe settings.

## 11. Git and GitHub Problems

### 11.1 Git Push Rejected

**Problem:**

Git rejects a push to GitHub.

**Solution:**

Check the repository remote:

```powershell
git remote -v
```

Check the current branch:

```powershell
git status
```

Pull remote changes when appropriate, resolve conflicts and push again.

### 11.2 Git Repository Not Connected

**Problem:**

The local project has no remote repository.

**Solution:**

Add the GitHub remote:

```powershell
git remote add origin https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation.git
```

Verify:

```powershell
git remote -v
```

### 11.3 GitHub Actions Failure

**Problem:**

A workflow job fails.

**Solution:**

1. Open the GitHub repository.
2. Select Actions.
3. Open the failed workflow run.
4. Select the failed job.
5. Inspect the failed step's logs.
6. Correct the error and push a new commit.

## 12. GitHub Actions Pipeline

The project contains three CI/CD jobs:

1. Python Tests
2. Docker Build and Publish
3. Kubernetes Deployment and Testing

The Kubernetes workflow creates a temporary Kind cluster on the GitHub-hosted runner.

The temporary cluster is used for automated deployment testing and is not permanent cloud hosting.

## 13. Security Issues

### 13.1 Environment File Accidentally Staged

**Problem:**

The actual `.env` file appears in Git status.

**Solution:**

Check the ignore rule:

```powershell
git check-ignore -v .env
```

If the file has already been tracked, adding it to `.gitignore` alone will not remove it from Git tracking.

Remove it from tracking using:

```powershell
git rm --cached .env
```

If secrets were exposed, rotate those credentials immediately.

### 13.2 Container Permission Error

**Problem:**

The application cannot write to a mounted directory.

**Solution:**

Verify the directory ownership and permissions for the configured non-root application user.

The Dockerfile uses user ID 10001.

The Kubernetes deployment specifies a matching security context.

## 14. General Debugging Practices

Follow these practices when investigating issues:

1. Read the complete error message.
2. Identify the failing module or service.
3. Inspect application logs.
4. Verify environment variables.
5. Check dependencies and package versions.
6. Run the relevant automated tests.
7. Review recent Git commits.
8. Verify the fix before committing changes.

## 15. Support and Project Repository

GitHub Repository:

https://github.com/MoulyaKumar29/High_Performance_Enterprise_Automation

For further information, refer to:

- architecture.md
- installation.md
- user_manual.md
- configuration.md
- api_documentation.md
- deployment.md

## 16. Conclusion

This troubleshooting guide provides solutions for common development, testing, configuration and deployment problems.

Following these procedures helps developers identify errors, maintain the application and improve deployment reliability.

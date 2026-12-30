
# Configuration Guide
# High-Performance Enterprise Automation System

## 1. Introduction

This guide explains how to configure the High-Performance Enterprise Automation System using environment variables and Pydantic Settings.

The application supports configurable settings for:

- Application information
- Environment selection
- Debug mode
- Database connection
- Redis configuration
- Worker configuration

## 2. Configuration Architecture

The project uses Pydantic Settings to manage application configuration.

Configuration file:

```text
src/config.py
```

Main configuration class:

```python
class Settings(BaseSettings):
```

The application loads configuration from:

1. Environment variables.
2. The `.env` file.
3. Default values defined in the Settings class.

Environment variables take precedence over `.env` values and defaults.

## 3. Application Settings

The following table describes the available settings.

| Variable | Default Value | Description |
|---|---|---|
| APP_NAME | High Performance Enterprise Automation | Application name |
| APP_VERSION | 1.0.0 | Application version |
| ENVIRONMENT | development | Execution environment |
| DEBUG | False | Debug mode |
| DATABASE_URL | sqlite+aiosqlite:///./automation.db | Database connection URL |
| REDIS_HOST | localhost | Redis hostname |
| REDIS_PORT | 6379 | Redis port |
| MAX_WORKERS | 4 | Worker configuration |

## 4. Environment Configuration

The application supports three environment values:

### Development

```env
ENVIRONMENT=development
DEBUG=True
```

Used during local development.

### Testing

```env
ENVIRONMENT=testing
DEBUG=False
```

Used for testing activities.

### Production

```env
ENVIRONMENT=production
DEBUG=False
```

Used for production-oriented configuration.

The application validates the environment value using Python Literal types.

DEBUG mode is not permitted when ENVIRONMENT is production.

## 5. Environment Variables File

Create the local environment file:

```powershell
Copy-Item .env.example .env
```

Example configuration:

```env
APP_NAME=High Performance Enterprise Automation
APP_VERSION=1.0.0

ENVIRONMENT=development
DEBUG=True

DATABASE_URL=sqlite+aiosqlite:///./automation.db

REDIS_HOST=localhost
REDIS_PORT=6379

MAX_WORKERS=4
```

Modify values according to the execution environment.

Important:

- Keep `.env` private.
- Do not commit `.env` to GitHub.
- Use `.env.example` to share sample configuration.
- Do not place passwords or sensitive credentials in public repositories.

## 6. Database Configuration

The project uses SQLAlchemy asynchronous database operations.

Default configuration:

```env
DATABASE_URL=sqlite+aiosqlite:///./automation.db
```

This configuration creates or accesses the SQLite database in the project working directory.

### Docker Configuration

The Docker Compose configuration uses:

```env
DATABASE_URL=sqlite+aiosqlite:////app/data/automation.db
```

The database is stored in the `/app/data` directory inside the container.

A Docker named volume is used to preserve database files.

### Kubernetes Configuration

The Kubernetes API deployment uses:

```env
DATABASE_URL=sqlite+aiosqlite:////app/data/automation.db
```

The application database directory is mounted using a PersistentVolumeClaim.

## 7. Redis Configuration

Redis configuration is controlled through:

```env
REDIS_HOST=localhost
REDIS_PORT=6379
```

For Docker Compose and Kubernetes deployments:

```env
REDIS_HOST=redis
REDIS_PORT=6379
```

The hostname `redis` refers to the Redis service inside the deployment environment.

The Redis container is configured with persistent storage in Docker Compose and Kubernetes.

Note: Redis settings provide the connection configuration. Actual Redis connectivity depends on the corresponding cache implementation.

## 8. Worker Configuration

The project includes a worker configuration variable:

```env
MAX_WORKERS=4
```

This value provides the configured worker limit.

The Pydantic settings validation requires a value greater than or equal to 1.

The actual concurrency behavior depends on the individual worker implementation.

## 9. Pydantic Validation

The application uses Pydantic Field validation.

### Worker Validation

```python
MAX_WORKERS: int = Field(default=4, ge=1)
```

This prevents zero or negative worker values.

### Redis Port Validation

```python
REDIS_PORT: int = Field(default=6379, ge=1, le=65535)
```

This restricts the Redis port to the valid TCP port range.

### Production Debug Validation

```python
@model_validator(mode="after")
def validate_production_settings(self):

    if self.ENVIRONMENT == "production" and self.DEBUG:
        raise ValueError("DEBUG must be False in production")

    return self
```

This prevents debug mode from being enabled in production.

## 10. Environment Variable Configuration

PowerShell can temporarily override application settings.

Example:

```powershell
$env:ENVIRONMENT = "production"
$env:DEBUG = "false"
```

Verify:

```powershell
py -c "from src.config import settings; print(settings.ENVIRONMENT); print(settings.DEBUG)"
```

Expected:

```text
production
False
```

Remove temporary variables:

```powershell
Remove-Item Env:ENVIRONMENT
Remove-Item Env:DEBUG
```

Temporary environment variables apply only to the current PowerShell session.

## 11. Configuration Testing

Automated configuration tests are located in:

```text
tests/test_config.py
```

Run the tests:

```powershell
py -m pytest tests/test_config.py -v
```

The configuration tests verify:

- Development configuration
- Production configuration
- Debug validation
- Worker count validation
- Redis port validation

The latest recorded configuration test result was:

5 tests passed.

## 12. Docker Environment Configuration

Docker Compose provides environment variables to the API container.

The configuration includes:

- ENVIRONMENT=production
- DEBUG=false
- DATABASE_URL
- REDIS_HOST
- REDIS_PORT
- MAX_WORKERS

The Docker deployment uses persistent volumes for database and application log storage.

Configuration file:

```text
docker-compose.yml
```

## 13. Kubernetes Environment Configuration

The Kubernetes API Deployment defines environment variables for:

- ENVIRONMENT
- DEBUG
- DATABASE_URL
- REDIS_HOST
- REDIS_PORT
- MAX_WORKERS

Configuration file:

```text
kubernetes/api-deployment.yaml
```

PersistentVolumeClaims provide database and Redis storage.

## 14. Security Best Practices

Follow these security practices:

1. Never commit the actual `.env` file.
2. Avoid exposing private credentials.
3. Use DEBUG=False in production.
4. Use environment variables for sensitive configuration.
5. Use a non-root application container.
6. Configure appropriate Redis authentication and network security before production.
7. Use managed secret storage for production deployments.
8. Restrict access to production configuration.

## 15. Troubleshooting

### Invalid Environment Value

Verify that ENVIRONMENT is one of:

```text
development
testing
production
```

### Debug Validation Error

When ENVIRONMENT is production, set:

```env
DEBUG=False
```

### Invalid Worker Count

Set MAX_WORKERS to a positive integer.

### Invalid Redis Port

Set REDIS_PORT within the range 1 to 65535.

### Database Connection Error

Verify the DATABASE_URL value and database file permissions.

### Environment Variable Not Loading

Check:

- The spelling of the variable.
- The `.env` file location.
- Whether the environment variable overrides the `.env` value.
- Whether the virtual environment is activated.

## 16. Conclusion

Pydantic Settings provides centralized application configuration and validation.

The same configuration system supports local development, testing, Docker and Kubernetes deployment environments.

This helps maintain consistent application settings across different execution environments.

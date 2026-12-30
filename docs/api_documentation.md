
# API Documentation
# High-Performance Enterprise Automation System

## 1. Introduction

This document describes the REST API provided by the High-Performance Enterprise Automation System.

The application uses FastAPI to provide REST endpoints for task management and application health monitoring.

## 2. Base URL

For local development:

```text
http://127.0.0.1:8000
```

## 3. Technology

- FastAPI
- Python
- SQLAlchemy
- SQLite
- Pydantic
- Asynchronous database operations

## 4. API Overview

The application provides the following endpoints.

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | / | Application welcome information |
| GET | /health | Application health check |
| POST | /tasks/ | Create a task |
| GET | /tasks/ | Retrieve all tasks |
| GET | /tasks/{task_id} | Retrieve a task by ID |
| PUT | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## 5. Application Endpoints

### 5.1 Home Endpoint

**Method:** GET

**URL:**

```text
/
```

**Description:**

Returns the application welcome message and running status.

**Example response:**

```json
{
  "message": "Welcome to High Performance Enterprise Automation System",
  "status": "Running"
}
```

### 5.2 Health Check Endpoint

**Method:** GET

**URL:**

```text
/health
```

**Description:**

Checks whether the application is responding.

**Example response:**

```json
{
  "status": "healthy",
  "application": "High Performance Enterprise Automation"
}
```

## 6. Task Management APIs

All task management endpoints use the `/tasks` prefix.

### 6.1 Create Task

**Method:** POST

**URL:**

```text
/tasks/
```

**Description:**

Creates a new task and stores it in the database.

**Request Body:**

```json
{
  "name": "Complete Python Project",
  "description": "Finish enterprise automation documentation"
}
```

**Request Fields:**

| Field | Type | Required |
|---|---|---|
| name | String | Yes |
| description | String or null | No |

**Example Response:**

```json
{
  "id": 1,
  "name": "Complete Python Project",
  "description": "Finish enterprise automation documentation",
  "status": "string"
}
```

The returned status contains the task's actual status value.

### 6.2 Get All Tasks

**Method:** GET

**URL:**

```text
/tasks/
```

**Description:**

Retrieves all task records from the database.

**Example Response:**

```json
[
  {
    "id": 1,
    "name": "Complete Python Project",
    "description": "Finish enterprise automation documentation",
    "status": "string"
  },
  {
    "id": 2,
    "name": "Test REST API",
    "description": "Verify API endpoints",
    "status": "string"
  }
]
```

The response is an array of task objects.

### 6.3 Get Task by ID

**Method:** GET

**URL:**

```text
/tasks/{task_id}
```

**Description:**

Retrieves a specific task using its unique ID.

**Path Parameter:**

| Parameter | Type | Description |
|---|---|---|
| task_id | Integer | Unique task identifier |

**Example Request:**

```text
/tasks/1
```

**Example Response:**

```json
{
  "id": 1,
  "name": "Complete Python Project",
  "description": "Finish enterprise automation documentation",
  "status": "string"
}
```

**Error Response:**

If the requested task does not exist:

```json
{
  "detail": "Task not found"
}
```

HTTP Status Code: 404

### 6.4 Update Task

**Method:** PUT

**URL:**

```text
/tasks/{task_id}
```

**Description:**

Updates an existing task.

**Path Parameter:**

| Parameter | Type | Description |
|---|---|---|
| task_id | Integer | Unique task identifier |

**Request Body:**

```json
{
  "name": "Updated Python Project",
  "description": "Updated project documentation",
  "status": "in_progress"
}
```

**Request Fields:**

| Field | Type | Required |
|---|---|---|
| name | String or null | No |
| description | String or null | No |
| status | String or null | No |

All fields are optional.

Only provided, non-null fields are applied during the update.

**Example Response:**

```json
{
  "id": 1,
  "name": "Updated Python Project",
  "description": "Updated project documentation",
  "status": "in_progress"
}
```

If the task does not exist, the API returns HTTP 404.

### 6.5 Delete Task

**Method:** DELETE

**URL:**

```text
/tasks/{task_id}
```

**Description:**

Deletes an existing task from the database.

**Path Parameter:**

| Parameter | Type | Description |
|---|---|---|
| task_id | Integer | Unique task identifier |

**Example Request:**

```text
/tasks/1
```

**Successful Response:**

```json
{
  "message": "Task deleted successfully"
}
```

If the task does not exist, the API returns HTTP 404.

## 7. HTTP Status Codes

The API uses the following response codes.

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 404 | Requested task not found |
| 422 | Request validation error |
| 500 | Internal server error |

## 8. Request and Response Schemas

The API schemas are defined in:

```text
src/api/schemas.py
```

### TaskCreate

Used when creating tasks.

Fields:

- name: Required string.
- description: Optional string or null.

### TaskResponse

Used for task responses.

Fields:

- id: Integer.
- name: String.
- description: Optional string or null.
- status: String.

The response model uses Pydantic attribute-based validation.

### TaskUpdate

Used when updating tasks.

Fields:

- name: Optional string.
- description: Optional string.
- status: Optional string.

## 9. Database Integration

The API uses SQLAlchemy asynchronous database sessions.

Database configuration is defined in:

```text
src/database/db.py
```

Database operations include:

- Creating task records.
- Reading task records.
- Updating task records.
- Deleting task records.

Changes are committed using asynchronous database operations.

## 10. Authentication

The current documented API routes do not define authentication or authorization dependencies.

Authentication should be implemented before exposing the API publicly in a production environment.

## 11. Interactive API Documentation

FastAPI automatically generates interactive API documentation.

Open the following URL:

```text
http://127.0.0.1:8000/docs
```

The Swagger interface allows users to:

- View available endpoints.
- Inspect request schemas.
- Enter request data.
- Execute API requests.
- Review responses and status codes.

Alternative OpenAPI documentation:

```text
http://127.0.0.1:8000/redoc
```

## 12. Running API Tests

The API tests are located in:

```text
tests/test_api.py
```

Run API tests:

```powershell
py -m pytest tests/test_api.py -v
```

Run the complete test suite:

```powershell
py -m pytest --cov=src --cov-report=term-missing
```

The latest recorded complete test result was:

- 56 tests passed.
- 0 failed.
- 82% code coverage.

## 13. API Source Files

The main API implementation is located in:

```text
src/
    api/
        main.py
        tasks.py
        schemas.py
```

Responsibilities:

- main.py: FastAPI application and application-level endpoints.
- tasks.py: Task management routes.
- schemas.py: Request and response models.

## 14. Conclusion

The High-Performance Enterprise Automation System provides REST APIs for task management and application health monitoring.

FastAPI, Pydantic and SQLAlchemy provide the foundation for request validation, response serialization and asynchronous database operations.

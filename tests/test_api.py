
import pytest

from fastapi.testclient import TestClient
from src.api.main import app


@pytest.fixture
def client():

    with TestClient(app) as test_client:
        yield test_client


# HOME API
def test_home_endpoint(client):

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running"


# HEALTH API
def test_health_endpoint(client):

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# CREATE TASK
def test_create_task(client):

    response = client.post(
        "/tasks/",
        json={
            "name": "Test Automation",
            "description": "Testing task creation"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Test Automation"
    assert data["status"] == "pending"


# GET ALL TASKS
def test_get_tasks(client):

    response = client.get("/tasks/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# GET TASK BY ID
def test_get_task_by_id(client):

    create_response = client.post(
        "/tasks/",
        json={
            "name": "Get Test",
            "description": "Testing get by ID"
        }
    )

    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id


# UPDATE TASK
def test_update_task(client):

    create_response = client.post(
        "/tasks/",
        json={
            "name": "Update Test",
            "description": "Before update"
        }
    )

    task_id = create_response.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"status": "completed"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "completed"


# DELETE TASK
def test_delete_task(client):

    create_response = client.post(
        "/tasks/",
        json={
            "name": "Delete Test",
            "description": "Testing deletion"
        }
    )

    task_id = create_response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted successfully"


# GET NONEXISTENT TASK
def test_get_nonexistent_task(client):

    response = client.get("/tasks/999999")

    assert response.status_code == 404


# UPDATE NONEXISTENT TASK
def test_update_nonexistent_task(client):

    response = client.put(
        "/tasks/999999",
        json={"status": "completed"}
    )

    assert response.status_code == 404


# DELETE NONEXISTENT TASK
def test_delete_nonexistent_task(client):

    response = client.delete("/tasks/999999")

    assert response.status_code == 404

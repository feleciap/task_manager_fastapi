import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def create_task(title="Test Task", description="Test Description", status=None):
    """Хелпер для создания задачи"""
    payload = {"title": title, "description": description}
    if status:
        payload["status"] = status
    response = client.post("/tasks/", json=payload)
    assert response.status_code in (200, 201)
    return response.json()


def test_crud_flow():
    task = create_task("CRUD Task", "Flow test")
    task_id = task["id"]
    assert task["status"] == "created"

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "CRUD Task"

    response = client.put(f"/tasks/{task_id}/status", params={"status": "in_progress"})
    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"

    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code in (200, 204)

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404


def test_create_task_invalid():
    response = client.post("/tasks/", json={"description": "Missing title"})
    assert response.status_code == 422


def test_update_status_valid_and_invalid():
    task = create_task("Update Task", "Valid/Invalid update")
    task_id = task["id"]

    response = client.put(f"/tasks/{task_id}/status", params={"status": "done"})
    assert response.status_code == 200
    assert response.json()["status"] == "done"

    response = client.put(f"/tasks/{task_id}/status", params={"status": "not_a_status"})
    assert response.status_code == 422


def test_delete_not_found():
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_list_tasks_with_filter():
    t1 = create_task("Filter Task 1", "Desc1", status="created")
    t2 = create_task("Filter Task 2", "Desc2", status="created")

    client.put(f"/tasks/{t2['id']}/status", params={"status": "in_progress"})

    response = client.get("/tasks/?status=created")
    assert response.status_code == 200
    data = response.json()
    assert all(task["status"] == "created" for task in data)

    response = client.get("/tasks/?status=in_progress")
    assert response.status_code == 200
    data = response.json()
    assert all(task["status"] == "in_progress" for task in data)

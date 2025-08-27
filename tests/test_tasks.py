import tempfile
import os
import pytest
from services.task_service import TaskService
from storage.storage import Storage
from models.task import Task


@pytest.fixture
def temp_storage():
    """Use a temporary JSON file for testing storage"""
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        filename = tmp.name
    storage = Storage(filename=filename)
    yield storage
    os.remove(filename)  # cleanup after test


@pytest.fixture
def service(temp_storage):
    """Provide TaskService with temporary storage"""
    return TaskService(temp_storage)


def test_add_task(service):
    task = service.add_task("Learn pytest")
    assert task.description == "Learn pytest"
    assert task.id == 1
    assert not task.completed


def test_complete_task(service):
    task = service.add_task("Finish homework")
    completed_task = service.complete_task(task.id)
    assert completed_task.completed is True

    # Reload from storage to confirm persistence
    tasks = service.list_all()
    assert tasks[0].completed is True


def test_delete_task(service):
    task1 = service.add_task("Task 1")
    task2 = service.add_task("Task 2")

    service.delete_task(task1.id)
    tasks = service.list_all()

    assert len(tasks) == 1
    assert tasks[0].id == task2.id
    assert tasks[0].description == "Task 2"


def test_list_all(service):
    service.add_task("Task A")
    service.add_task("Task B")
    tasks = service.list_all()

    assert len(tasks) == 2
    assert tasks[0].description == "Task A"
    assert tasks[1].description == "Task B"

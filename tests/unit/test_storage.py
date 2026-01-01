import pytest
from todo.storage import InMemoryStore
from todo.models import Status

def test_add_task():
    store = InMemoryStore()
    task = store.add_task("Test", "Desc")
    assert task.id == 1
    assert task.title == "Test"
    assert len(store.tasks) == 1

def test_get_all_tasks_sorting():
    store = InMemoryStore()
    store.add_task("Task 1")
    store.add_task("Task 2")
    tasks = store.get_all_tasks()
    assert tasks[0].id == 1
    assert tasks[1].id == 2

def test_complete_task():
    store = InMemoryStore()
    task = store.add_task("Task")
    assert store.complete_task(task.id) is True
    assert store.tasks[task.id].status == Status.COMPLETED

def test_delete_task():
    store = InMemoryStore()
    task = store.add_task("Task")
    assert store.delete_task(task.id) is True
    assert len(store.tasks) == 0

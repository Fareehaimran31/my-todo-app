from todo.models import TodoTask, Status

def test_todo_task_initialization():
    task = TodoTask(id=1, title="Test Task")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == ""
    assert task.status == Status.PENDING
    assert isinstance(task.created_at, str)

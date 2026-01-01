from typing import Dict, List
from datetime import datetime
from .models import TodoTask, Status

class InMemoryStore:
    def __init__(self):
        self.tasks: Dict[int, TodoTask] = {}
        self.next_id: int = 1

    def _generate_id(self) -> int:
        id_val = self.next_id
        self.next_id += 1
        return id_val

    def add_task(self, title: str, description: str = "") -> TodoTask:
        task_id = self._generate_id()
        task = TodoTask(
            id=task_id,
            title=title,
            description=description,
            status=Status.PENDING,
            created_at=datetime.now().isoformat()
        )
        self.tasks[task_id] = task
        return task

    def get_all_tasks(self) -> List[TodoTask]:
        # Sort by creation date (oldest first) per spec
        return sorted(self.tasks.values(), key=lambda t: t.created_at)

    def complete_task(self, task_id: int) -> bool:
        if task_id in self.tasks:
            self.tasks[task_id].status = Status.COMPLETED
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

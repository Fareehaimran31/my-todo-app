from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime

class Status(Enum):
    PENDING = "pending"
    COMPLETED = "completed"

@dataclass
class TodoTask:
    id: int
    title: str
    description: str = ""
    status: Status = Status.PENDING
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

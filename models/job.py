from dataclasses import dataclass
from datetime import datetime


@dataclass
class Job:
    id: str
    command: str
    state: str = "pending"
    attempts: int = 0
    max_retries: int = 3
    created_at: str = datetime.now().isoformat()
    updated_at: str = datetime.now().isoformat()
    run_at: float = 0
import json
from pathlib import Path

from pydantic import TypeAdapter

from .schemas import Task


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"
TASKS_ADAPTER = TypeAdapter(list[Task])


def load_tasks() -> list[Task]:
    """Read all task records from the local JSON data file."""
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as handle:
        return TASKS_ADAPTER.validate_python(json.load(handle))


def save_tasks(tasks: list[Task]) -> None:
    """Persist task records back to disk."""
    with DATA_FILE.open("w", encoding="utf-8") as handle:
        json.dump(TASKS_ADAPTER.dump_python(tasks, mode="json"), handle, indent=2)


def next_task_id(tasks: list[Task]) -> int:
    """Generate the next numeric ID based on the existing records."""
    return max((task.id for task in tasks), default=0) + 1

from __future__ import annotations

from datetime import datetime, timezone

from .schemas import Task, TaskCreate, TaskStatus, TaskUpdate
from .store import load_tasks, next_task_id, save_tasks


def list_tasks(status: TaskStatus | None = None, q: str | None = None) -> list[Task]:
    """Return task records, optionally filtered by status and search text."""
    tasks = load_tasks()
    filtered: list[Task] = []
    query = q.casefold() if q else None

    for task in tasks:
        if status and task.status != status:
            continue
        if query and query not in task.title.casefold() and query not in task.description.casefold():
            continue
        filtered.append(task)

    return filtered


def get_task(task_id: int) -> Task | None:
    """Find a single task by ID."""
    tasks = load_tasks()
    return next((task for task in tasks if task.id == task_id), None)


def create_task(payload: TaskCreate) -> Task:
    """Create a new task and persist it."""
    tasks = load_tasks()
    task = Task(
        id=next_task_id(tasks),
        title=payload.title,
        description=payload.description,
        status=TaskStatus.open,
        priority=payload.priority,
        created_at=datetime.now(timezone.utc),
        completed_at=None,
    )
    tasks.append(task)
    save_tasks(tasks)
    return task


def complete_task(task_id: int) -> Task | None:
    """Mark a task as completed."""
    tasks = load_tasks()

    for task in tasks:
        if task.id == task_id:
            task.status = TaskStatus.done
            task.completed_at = datetime.now(timezone.utc)
            save_tasks(tasks)
            return task

    return None


def update_task(task_id: int, payload: TaskUpdate) -> Task | None:
    """Update the editable fields of a task and persist it."""
    tasks = load_tasks()

    for task in tasks:
        if task.id == task_id:
            task.title = payload.title
            task.description = payload.description
            task.priority = payload.priority
            save_tasks(tasks)
            return task

    return None

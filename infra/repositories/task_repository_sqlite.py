"""Implementacao SQLite do TaskRepository."""
from datetime import date, datetime
from typing import List, Optional

from domain.entities.task import Task
from domain.value_objects.priority import Priority
from domain.value_objects.status import Status
from infra.db.database import Database
from use_cases.ports.task_repository import TaskRepository


class SqliteTaskRepository(TaskRepository):
    """Adapta o contrato TaskRepository para o SQLite."""

    def __init__(self, database: Database) -> None:
        self._db = database

    @staticmethod
    def _to_entity(row) -> Task:
        due_raw = row["due_date"]
        return Task(
            id=row["id"],
            list_id=row["list_id"],
            title=row["title"],
            description=row["description"],
            priority=Priority(row["priority"]),
            status=Status(row["status"]),
            due_date=date.fromisoformat(due_raw) if due_raw else None,
            created_at=datetime.fromisoformat(row["created_at"]),
        )

    def add(self, task: Task) -> Task:
        with self._db.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO tasks "
                "(list_id, title, description, priority, status, "
                "due_date, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    task.list_id,
                    task.title,
                    task.description,
                    task.priority.value,
                    task.status.value,
                    task.due_date.isoformat() if task.due_date else None,
                    task.created_at.isoformat(),
                ),
            )
            task.id = cursor.lastrowid
        return task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        with self._db.connect() as conn:
            row = conn.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
        return self._to_entity(row) if row else None

    def list_by_list_id(
        self, list_id: int, status: Optional[Status] = None
    ) -> List[Task]:
        query = "SELECT * FROM tasks WHERE list_id = ?"
        params: list = [list_id]
        if status is not None:
            query += " AND status = ?"
            params.append(status.value)
        query += " ORDER BY created_at"
        with self._db.connect() as conn:
            rows = conn.execute(query, params).fetchall()
        return [self._to_entity(row) for row in rows]

    def update(self, task: Task) -> Task:
        with self._db.connect() as conn:
            conn.execute(
                "UPDATE tasks SET title = ?, description = ?, "
                "priority = ?, status = ?, due_date = ? WHERE id = ?",
                (
                    task.title,
                    task.description,
                    task.priority.value,
                    task.status.value,
                    task.due_date.isoformat() if task.due_date else None,
                    task.id,
                ),
            )
        return task

    def delete(self, task_id: int) -> None:
        with self._db.connect() as conn:
            conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

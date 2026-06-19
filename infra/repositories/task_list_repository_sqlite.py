"""Implementacao SQLite do TaskListRepository."""
from datetime import datetime
from typing import List, Optional

from domain.entities.task_list import TaskList
from infra.db.database import Database
from use_cases.ports.task_list_repository import TaskListRepository


class SqliteTaskListRepository(TaskListRepository):
    """Adapta o contrato TaskListRepository para o SQLite.

    Como implementa fielmente a interface, e substituivel por qualquer
    outra implementacao (ex.: a versao em memoria) sem que os use cases
    percebam a diferenca (Liskov).
    """

    def __init__(self, database: Database) -> None:
        self._db = database

    @staticmethod
    def _to_entity(row) -> TaskList:
        return TaskList(
            id=row["id"],
            name=row["name"],
            description=row["description"],
            created_at=datetime.fromisoformat(row["created_at"]),
        )

    def add(self, task_list: TaskList) -> TaskList:
        with self._db.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO task_lists (name, description, created_at) "
                "VALUES (?, ?, ?)",
                (
                    task_list.name,
                    task_list.description,
                    task_list.created_at.isoformat(),
                ),
            )
            task_list.id = cursor.lastrowid
        return task_list

    def get_by_id(self, list_id: int) -> Optional[TaskList]:
        with self._db.connect() as conn:
            row = conn.execute(
                "SELECT * FROM task_lists WHERE id = ?", (list_id,)
            ).fetchone()
        return self._to_entity(row) if row else None

    def list_all(self) -> List[TaskList]:
        with self._db.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM task_lists ORDER BY created_at"
            ).fetchall()
        return [self._to_entity(row) for row in rows]

    def delete(self, list_id: int) -> None:
        with self._db.connect() as conn:
            conn.execute(
                "DELETE FROM task_lists WHERE id = ?", (list_id,)
            )

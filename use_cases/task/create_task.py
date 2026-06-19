"""Caso de uso: adicionar uma tarefa a uma lista.

Historia de usuario: "Como usuario, quero adicionar uma tarefa a uma
lista para registrar algo que preciso fazer."
"""
from datetime import date
from typing import Optional

from domain.entities.task import Task
from domain.value_objects.priority import Priority
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_list_repository import TaskListRepository
from use_cases.ports.task_repository import TaskRepository


class CreateTask:
    """Cria uma tarefa garantindo que a lista de destino existe."""

    def __init__(
        self,
        task_repository: TaskRepository,
        list_repository: TaskListRepository,
    ) -> None:
        self._task_repository = task_repository
        self._list_repository = list_repository

    def execute(
        self,
        list_id: int,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        due_date: Optional[date] = None,
    ) -> Task:
        if self._list_repository.get_by_id(list_id) is None:
            raise EntityNotFoundError(
                f"Lista {list_id} nao encontrada."
            )
        task = Task(
            title=title,
            list_id=list_id,
            description=description,
            priority=priority,
            due_date=due_date,
        )
        return self._task_repository.add(task)

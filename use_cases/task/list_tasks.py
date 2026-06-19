"""Caso de uso: listar as tarefas de uma lista, com filtro de status.

Historia de usuario: "Como usuario, quero ver as tarefas de uma lista,
podendo filtrar pelas que estao pendentes ou concluidas."
"""
from typing import List, Optional

from domain.entities.task import Task
from domain.value_objects.status import Status
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_list_repository import TaskListRepository
from use_cases.ports.task_repository import TaskRepository


class ListTasks:
    """Lista as tarefas de uma lista existente."""

    def __init__(
        self,
        task_repository: TaskRepository,
        list_repository: TaskListRepository,
    ) -> None:
        self._task_repository = task_repository
        self._list_repository = list_repository

    def execute(
        self, list_id: int, status: Optional[Status] = None
    ) -> List[Task]:
        if self._list_repository.get_by_id(list_id) is None:
            raise EntityNotFoundError(
                f"Lista {list_id} nao encontrada."
            )
        return self._task_repository.list_by_list_id(list_id, status)

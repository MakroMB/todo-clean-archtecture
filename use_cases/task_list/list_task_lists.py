"""Caso de uso: listar todas as listas de tarefas."""
from typing import List

from domain.entities.task_list import TaskList
from use_cases.ports.task_list_repository import TaskListRepository


class ListTaskLists:
    """Recupera todas as listas cadastradas."""

    def __init__(self, repository: TaskListRepository) -> None:
        self._repository = repository

    def execute(self) -> List[TaskList]:
        return self._repository.list_all()

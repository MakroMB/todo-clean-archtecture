"""Caso de uso: excluir uma tarefa.

Historia de usuario: "Como usuario, quero excluir uma tarefa que nao
preciso mais acompanhar."
"""
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_repository import TaskRepository


class DeleteTask:
    """Remove uma tarefa existente."""

    def __init__(self, task_repository: TaskRepository) -> None:
        self._task_repository = task_repository

    def execute(self, task_id: int) -> None:
        if self._task_repository.get_by_id(task_id) is None:
            raise EntityNotFoundError(
                f"Tarefa {task_id} nao encontrada."
            )
        self._task_repository.delete(task_id)

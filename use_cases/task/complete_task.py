"""Caso de uso: marcar uma tarefa como concluida.

Historia de usuario: "Como usuario, quero marcar uma tarefa como
concluida para acompanhar meu progresso."
"""
from domain.entities.task import Task
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_repository import TaskRepository


class CompleteTask:
    """Conclui uma tarefa delegando a regra de transicao a entidade."""

    def __init__(self, task_repository: TaskRepository) -> None:
        self._task_repository = task_repository

    def execute(self, task_id: int) -> Task:
        task = self._task_repository.get_by_id(task_id)
        if task is None:
            raise EntityNotFoundError(
                f"Tarefa {task_id} nao encontrada."
            )
        # A regra "nao concluir duas vezes" pertence a entidade.
        task.mark_as_done()
        return self._task_repository.update(task)

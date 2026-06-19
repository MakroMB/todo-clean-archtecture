"""Caso de uso: editar os detalhes de uma tarefa.

Historia de usuario: "Como usuario, quero editar o titulo, a descricao,
a prioridade ou o prazo de uma tarefa."
"""
from datetime import date
from typing import Optional

from domain.entities.task import Task
from domain.value_objects.priority import Priority
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_repository import TaskRepository


class UpdateTask:
    """Atualiza atributos editaveis de uma tarefa existente."""

    def __init__(self, task_repository: TaskRepository) -> None:
        self._task_repository = task_repository

    def execute(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None,
        due_date: Optional[date] = None,
    ) -> Task:
        task = self._task_repository.get_by_id(task_id)
        if task is None:
            raise EntityNotFoundError(
                f"Tarefa {task_id} nao encontrada."
            )
        task.update_details(
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
        )
        return self._task_repository.update(task)

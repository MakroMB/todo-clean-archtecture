"""Caso de uso: criar uma nova lista de tarefas.

Historia de usuario: "Como usuario, quero criar uma lista para
organizar minhas tarefas por contexto (ex.: Trabalho, Estudos)."
"""
from domain.entities.task_list import TaskList
from use_cases.ports.task_list_repository import TaskListRepository


class CreateTaskList:
    """Cada use case tem uma unica responsabilidade (SRP) e recebe suas
    dependencias por construtor (DIP), o que o torna trivial de testar.
    """

    def __init__(self, repository: TaskListRepository) -> None:
        self._repository = repository

    def execute(self, name: str, description: str = "") -> TaskList:
        # A propria entidade valida o nome ao ser instanciada.
        task_list = TaskList(name=name, description=description)
        return self._repository.add(task_list)

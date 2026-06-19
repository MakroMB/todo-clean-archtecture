"""Caso de uso: excluir uma lista e suas tarefas associadas."""
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_list_repository import TaskListRepository
from use_cases.ports.task_repository import TaskRepository


class DeleteTaskList:
    """Remove uma lista e, em cascata, todas as tarefas dela.

    A regra de cascata vive aqui, na aplicacao, e nao depende do banco:
    funciona igual com SQLite ou com o repositorio em memoria dos testes.
    """

    def __init__(
        self,
        list_repository: TaskListRepository,
        task_repository: TaskRepository,
    ) -> None:
        self._list_repository = list_repository
        self._task_repository = task_repository

    def execute(self, list_id: int) -> None:
        task_list = self._list_repository.get_by_id(list_id)
        if task_list is None:
            raise EntityNotFoundError(
                f"Lista {list_id} nao encontrada."
            )
        for task in self._task_repository.list_by_list_id(list_id):
            self._task_repository.delete(task.id)
        self._list_repository.delete(list_id)

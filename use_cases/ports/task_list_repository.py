"""Port (interface) do repositorio de listas de tarefas."""
from abc import ABC, abstractmethod
from typing import List, Optional

from domain.entities.task_list import TaskList


class TaskListRepository(ABC):
    """Contrato de persistencia para a entidade TaskList."""

    @abstractmethod
    def add(self, task_list: TaskList) -> TaskList:
        """Persiste uma nova lista e a retorna com id atribuido."""

    @abstractmethod
    def get_by_id(self, list_id: int) -> Optional[TaskList]:
        """Recupera uma lista pelo id, ou None se nao existir."""

    @abstractmethod
    def list_all(self) -> List[TaskList]:
        """Retorna todas as listas cadastradas."""

    @abstractmethod
    def delete(self, list_id: int) -> None:
        """Remove uma lista pelo id."""

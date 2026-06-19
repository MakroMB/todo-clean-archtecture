"""Port (interface) do repositorio de tarefas.

Definir a interface aqui, na camada de aplicacao, inverte a
dependencia: os use cases dependem desta abstracao, e a infraestrutura
(SQLite, memoria) e que depende dela ao implementa-la. Isso e o "D" de
SOLID (Dependency Inversion). Manter repositorios de Task e TaskList
separados atende ao "I" (Interface Segregation): nenhum cliente e
forcado a depender de metodos que nao usa.
"""
from abc import ABC, abstractmethod
from typing import List, Optional

from domain.entities.task import Task
from domain.value_objects.status import Status


class TaskRepository(ABC):
    """Contrato de persistencia para a entidade Task."""

    @abstractmethod
    def add(self, task: Task) -> Task:
        """Persiste uma nova tarefa e a retorna com id atribuido."""

    @abstractmethod
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Recupera uma tarefa pelo id, ou None se nao existir."""

    @abstractmethod
    def list_by_list_id(
        self, list_id: int, status: Optional[Status] = None
    ) -> List[Task]:
        """Lista as tarefas de uma lista, opcionalmente por status."""

    @abstractmethod
    def update(self, task: Task) -> Task:
        """Atualiza uma tarefa existente."""

    @abstractmethod
    def delete(self, task_id: int) -> None:
        """Remove uma tarefa pelo id."""

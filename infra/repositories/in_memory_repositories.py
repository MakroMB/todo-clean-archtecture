"""Repositorios em memoria.

Usados nos testes unitarios para isolar os use cases da infraestrutura
real. Como implementam exatamente os mesmos ports que as versoes SQLite,
sao plenamente substituiveis (Liskov / Dependency Inversion): o use case
nao sabe nem se importa se esta falando com SQLite ou com um dicionario.
"""
from typing import Dict, List, Optional

from domain.entities.task import Task
from domain.entities.task_list import TaskList
from domain.value_objects.status import Status
from use_cases.ports.task_list_repository import TaskListRepository
from use_cases.ports.task_repository import TaskRepository


class InMemoryTaskListRepository(TaskListRepository):
    """Armazena listas num dicionario na memoria."""

    def __init__(self) -> None:
        self._items: Dict[int, TaskList] = {}
        self._next_id = 1

    def add(self, task_list: TaskList) -> TaskList:
        task_list.id = self._next_id
        self._items[self._next_id] = task_list
        self._next_id += 1
        return task_list

    def get_by_id(self, list_id: int) -> Optional[TaskList]:
        return self._items.get(list_id)

    def list_all(self) -> List[TaskList]:
        return list(self._items.values())

    def delete(self, list_id: int) -> None:
        self._items.pop(list_id, None)


class InMemoryTaskRepository(TaskRepository):
    """Armazena tarefas num dicionario na memoria."""

    def __init__(self) -> None:
        self._items: Dict[int, Task] = {}
        self._next_id = 1

    def add(self, task: Task) -> Task:
        task.id = self._next_id
        self._items[self._next_id] = task
        self._next_id += 1
        return task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        return self._items.get(task_id)

    def list_by_list_id(
        self, list_id: int, status: Optional[Status] = None
    ) -> List[Task]:
        tarefas = [
            t for t in self._items.values() if t.list_id == list_id
        ]
        if status is not None:
            tarefas = [t for t in tarefas if t.status == status]
        return tarefas

    def update(self, task: Task) -> Task:
        self._items[task.id] = task
        return task

    def delete(self, task_id: int) -> None:
        self._items.pop(task_id, None)

"""Fixtures compartilhadas pelos testes.

Os repositorios em memoria substituem a infraestrutura real, permitindo
testar a logica de negocio dos use cases de forma rapida e isolada.
"""
import pytest

from infra.repositories.in_memory_repositories import (
    InMemoryTaskListRepository,
    InMemoryTaskRepository,
)


@pytest.fixture
def list_repository():
    return InMemoryTaskListRepository()


@pytest.fixture
def task_repository():
    return InMemoryTaskRepository()


@pytest.fixture
def lista_exemplo(list_repository):
    """Cria e devolve uma lista ja persistida para uso nos testes."""
    from domain.entities.task_list import TaskList

    return list_repository.add(TaskList(name="Estudos"))

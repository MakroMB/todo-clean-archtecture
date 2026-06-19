"""Testes do use case DeleteTaskList (incluindo cascata)."""
import pytest

from domain.entities.task import Task
from use_cases.exceptions import EntityNotFoundError
from use_cases.task_list.delete_task_list import DeleteTaskList


def test_excluir_lista_remove_tarefas_em_cascata(
    task_repository, list_repository, lista_exemplo
):
    task_repository.add(Task(title="X", list_id=lista_exemplo.id))
    task_repository.add(Task(title="Y", list_id=lista_exemplo.id))

    use_case = DeleteTaskList(list_repository, task_repository)
    use_case.execute(lista_exemplo.id)

    assert list_repository.get_by_id(lista_exemplo.id) is None
    assert task_repository.list_by_list_id(lista_exemplo.id) == []


def test_excluir_lista_inexistente_falha(
    task_repository, list_repository
):
    use_case = DeleteTaskList(list_repository, task_repository)
    with pytest.raises(EntityNotFoundError):
        use_case.execute(404)

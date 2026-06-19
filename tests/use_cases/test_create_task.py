"""Testes do use case CreateTask."""
import pytest

from domain.value_objects.priority import Priority
from use_cases.exceptions import EntityNotFoundError
from use_cases.task.create_task import CreateTask


def test_cria_tarefa_em_lista_existente(
    task_repository, list_repository, lista_exemplo
):
    use_case = CreateTask(task_repository, list_repository)
    tarefa = use_case.execute(
        list_id=lista_exemplo.id,
        title="Resolver Ross cap. 3",
        priority=Priority.HIGH,
    )
    assert tarefa.id is not None
    assert tarefa.list_id == lista_exemplo.id
    assert tarefa.priority == Priority.HIGH


def test_cria_tarefa_em_lista_inexistente_falha(
    task_repository, list_repository
):
    use_case = CreateTask(task_repository, list_repository)
    with pytest.raises(EntityNotFoundError):
        use_case.execute(list_id=999, title="Orfã")


def test_titulo_vazio_nao_cria_tarefa(
    task_repository, list_repository, lista_exemplo
):
    use_case = CreateTask(task_repository, list_repository)
    with pytest.raises(ValueError):
        use_case.execute(list_id=lista_exemplo.id, title="")
    assert task_repository.list_by_list_id(lista_exemplo.id) == []

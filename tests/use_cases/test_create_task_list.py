"""Testes do use case CreateTaskList."""
import pytest

from use_cases.task_list.create_task_list import CreateTaskList


def test_cria_e_persiste_lista(list_repository):
    use_case = CreateTaskList(list_repository)
    lista = use_case.execute(name="Quant", description="Estudos quant")
    assert lista.id is not None
    assert list_repository.get_by_id(lista.id).name == "Quant"


def test_nome_invalido_nao_persiste(list_repository):
    use_case = CreateTaskList(list_repository)
    with pytest.raises(ValueError):
        use_case.execute(name="")
    assert list_repository.list_all() == []

"""Testes da entidade TaskList."""
import pytest

from domain.entities.task_list import TaskList


def test_criar_lista_valida():
    lista = TaskList(name="Trabalho", description="Pendencias")
    assert lista.name == "Trabalho"


def test_nome_vazio_e_rejeitado():
    with pytest.raises(ValueError):
        TaskList(name="")


def test_renomear_lista():
    lista = TaskList(name="Antigo")
    lista.rename("Novo")
    assert lista.name == "Novo"


def test_renomear_com_nome_invalido_falha():
    lista = TaskList(name="Valido")
    with pytest.raises(ValueError):
        lista.rename("   ")

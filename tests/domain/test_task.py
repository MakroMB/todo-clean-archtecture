"""Testes da entidade Task (regras de negocio puras)."""
from datetime import date, timedelta

import pytest

from domain.entities.task import Task
from domain.value_objects.status import Status


def test_criar_tarefa_valida():
    tarefa = Task(title="Estudar Kalman", list_id=1)
    assert tarefa.title == "Estudar Kalman"
    assert tarefa.status == Status.PENDING


def test_titulo_vazio_e_rejeitado():
    with pytest.raises(ValueError):
        Task(title="   ", list_id=1)


def test_titulo_muito_longo_e_rejeitado():
    with pytest.raises(ValueError):
        Task(title="x" * 121, list_id=1)


def test_mark_as_done_altera_status():
    tarefa = Task(title="Ler artigo", list_id=1)
    tarefa.mark_as_done()
    assert tarefa.status == Status.DONE


def test_concluir_tarefa_ja_concluida_falha():
    tarefa = Task(title="Ler artigo", list_id=1)
    tarefa.mark_as_done()
    with pytest.raises(ValueError):
        tarefa.mark_as_done()


def test_tarefa_atrasada():
    ontem = date.today() - timedelta(days=1)
    tarefa = Task(title="Entregar", list_id=1, due_date=ontem)
    assert tarefa.is_overdue() is True


def test_tarefa_concluida_nao_fica_atrasada():
    ontem = date.today() - timedelta(days=1)
    tarefa = Task(title="Entregar", list_id=1, due_date=ontem)
    tarefa.mark_as_done()
    assert tarefa.is_overdue() is False


def test_tarefa_sem_prazo_nunca_atrasa():
    tarefa = Task(title="Algum dia", list_id=1)
    assert tarefa.is_overdue() is False

"""Testes do use case ListTasks (incluindo filtro por status)."""
import pytest

from domain.entities.task import Task
from domain.value_objects.status import Status
from use_cases.exceptions import EntityNotFoundError
from use_cases.task.complete_task import CompleteTask
from use_cases.task.list_tasks import ListTasks


def _semear(task_repository, list_id):
    task_repository.add(Task(title="A", list_id=list_id))
    task_repository.add(Task(title="B", list_id=list_id))
    concluida = task_repository.add(Task(title="C", list_id=list_id))
    CompleteTask(task_repository).execute(concluida.id)


def test_lista_todas_as_tarefas(
    task_repository, list_repository, lista_exemplo
):
    _semear(task_repository, lista_exemplo.id)
    use_case = ListTasks(task_repository, list_repository)
    assert len(use_case.execute(lista_exemplo.id)) == 3


def test_filtra_apenas_concluidas(
    task_repository, list_repository, lista_exemplo
):
    _semear(task_repository, lista_exemplo.id)
    use_case = ListTasks(task_repository, list_repository)
    concluidas = use_case.execute(lista_exemplo.id, Status.DONE)
    assert len(concluidas) == 1
    assert concluidas[0].title == "C"


def test_filtra_apenas_pendentes(
    task_repository, list_repository, lista_exemplo
):
    _semear(task_repository, lista_exemplo.id)
    use_case = ListTasks(task_repository, list_repository)
    pendentes = use_case.execute(lista_exemplo.id, Status.PENDING)
    assert len(pendentes) == 2


def test_listar_de_lista_inexistente_falha(
    task_repository, list_repository
):
    use_case = ListTasks(task_repository, list_repository)
    with pytest.raises(EntityNotFoundError):
        use_case.execute(999)

"""Testes do use case CompleteTask."""
import pytest

from domain.entities.task import Task
from domain.value_objects.status import Status
from use_cases.exceptions import EntityNotFoundError
from use_cases.task.complete_task import CompleteTask


def test_conclui_tarefa(task_repository, lista_exemplo):
    tarefa = task_repository.add(
        Task(title="Revisar", list_id=lista_exemplo.id)
    )
    use_case = CompleteTask(task_repository)
    resultado = use_case.execute(tarefa.id)
    assert resultado.status == Status.DONE
    assert task_repository.get_by_id(tarefa.id).status == Status.DONE


def test_concluir_tarefa_inexistente_falha(task_repository):
    use_case = CompleteTask(task_repository)
    with pytest.raises(EntityNotFoundError):
        use_case.execute(123)


def test_concluir_tarefa_ja_concluida_falha(
    task_repository, lista_exemplo
):
    tarefa = task_repository.add(
        Task(title="Revisar", list_id=lista_exemplo.id)
    )
    use_case = CompleteTask(task_repository)
    use_case.execute(tarefa.id)
    with pytest.raises(ValueError):
        use_case.execute(tarefa.id)

"""Serializadores (presenters) entidade -> dict pronto para JSON.

Manter a serializacao aqui, na camada de interface, evita que o dominio
conheca formatos de saida. As entidades nao sabem o que e JSON.
"""
from domain.entities.task import Task
from domain.entities.task_list import TaskList


def serialize_task_list(task_list: TaskList) -> dict:
    return {
        "id": task_list.id,
        "name": task_list.name,
        "description": task_list.description,
        "created_at": task_list.created_at.isoformat(),
    }


def serialize_task(task: Task) -> dict:
    return {
        "id": task.id,
        "list_id": task.list_id,
        "title": task.title,
        "description": task.description,
        "priority": task.priority.value,
        "status": task.status.value,
        "due_date": task.due_date.isoformat() if task.due_date else None,
        "is_overdue": task.is_overdue(),
        "created_at": task.created_at.isoformat(),
    }

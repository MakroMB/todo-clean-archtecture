"""Rotas HTTP para tarefas (interface adapter)."""
from datetime import date

from flask import Blueprint, jsonify, request

from app.serializers import serialize_task
from domain.value_objects.priority import Priority
from domain.value_objects.status import Status
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_list_repository import TaskListRepository
from use_cases.ports.task_repository import TaskRepository
from use_cases.task.complete_task import CompleteTask
from use_cases.task.create_task import CreateTask
from use_cases.task.delete_task import DeleteTask
from use_cases.task.list_tasks import ListTasks
from use_cases.task.update_task import UpdateTask


def _parse_due_date(value):
    if not value:
        return None
    return date.fromisoformat(value)


def make_task_blueprint(
    task_repository: TaskRepository,
    list_repository: TaskListRepository,
) -> Blueprint:
    bp = Blueprint("tasks", __name__, url_prefix="/api")

    @bp.get("/lists/<int:list_id>/tasks")
    def list_tasks(list_id: int):
        status_arg = request.args.get("status")
        try:
            status = Status.from_value(status_arg) if status_arg else None
            use_case = ListTasks(task_repository, list_repository)
            tarefas = use_case.execute(list_id, status)
        except EntityNotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify([serialize_task(t) for t in tarefas])

    @bp.post("/lists/<int:list_id>/tasks")
    def create_task(list_id: int):
        data = request.get_json(silent=True) or {}
        try:
            priority = Priority.from_value(
                data.get("priority", "medium")
            )
            use_case = CreateTask(task_repository, list_repository)
            criada = use_case.execute(
                list_id=list_id,
                title=data.get("title", ""),
                description=data.get("description", ""),
                priority=priority,
                due_date=_parse_due_date(data.get("due_date")),
            )
        except EntityNotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify(serialize_task(criada)), 201

    @bp.patch("/tasks/<int:task_id>/complete")
    def complete_task(task_id: int):
        try:
            use_case = CompleteTask(task_repository)
            tarefa = use_case.execute(task_id)
        except EntityNotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify(serialize_task(tarefa))

    @bp.patch("/tasks/<int:task_id>")
    def update_task(task_id: int):
        data = request.get_json(silent=True) or {}
        try:
            priority = (
                Priority.from_value(data["priority"])
                if "priority" in data
                else None
            )
            due_date = (
                _parse_due_date(data["due_date"])
                if "due_date" in data
                else None
            )
            use_case = UpdateTask(task_repository)
            tarefa = use_case.execute(
                task_id=task_id,
                title=data.get("title"),
                description=data.get("description"),
                priority=priority,
                due_date=due_date,
            )
        except EntityNotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify(serialize_task(tarefa))

    @bp.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        try:
            use_case = DeleteTask(task_repository)
            use_case.execute(task_id)
        except EntityNotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        return "", 204

    return bp

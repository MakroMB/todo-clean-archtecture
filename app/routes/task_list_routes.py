"""Rotas HTTP para listas de tarefas (interface adapter).

As rotas sao "controllers": traduzem requisicoes HTTP em chamadas de
use case e respostas HTTP em JSON. Nao contem regra de negocio. Recebem
os repositorios por injecao via factory, montando os use cases.
"""
from flask import Blueprint, jsonify, request

from app.serializers import serialize_task_list
from use_cases.exceptions import EntityNotFoundError
from use_cases.ports.task_list_repository import TaskListRepository
from use_cases.ports.task_repository import TaskRepository
from use_cases.task_list.create_task_list import CreateTaskList
from use_cases.task_list.delete_task_list import DeleteTaskList
from use_cases.task_list.list_task_lists import ListTaskLists


def make_task_list_blueprint(
    list_repository: TaskListRepository,
    task_repository: TaskRepository,
) -> Blueprint:
    bp = Blueprint("task_lists", __name__, url_prefix="/api/lists")

    @bp.get("")
    def list_all():
        use_case = ListTaskLists(list_repository)
        listas = use_case.execute()
        return jsonify([serialize_task_list(item) for item in listas])

    @bp.post("")
    def create():
        data = request.get_json(silent=True) or {}
        try:
            use_case = CreateTaskList(list_repository)
            criada = use_case.execute(
                name=data.get("name", ""),
                description=data.get("description", ""),
            )
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify(serialize_task_list(criada)), 201

    @bp.delete("/<int:list_id>")
    def delete(list_id: int):
        try:
            use_case = DeleteTaskList(list_repository, task_repository)
            use_case.execute(list_id)
        except EntityNotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        return "", 204

    return bp

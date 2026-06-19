"""Application factory: o "composition root" da aplicacao.

E o unico ponto que conhece as implementacoes concretas. Aqui o grafo
de dependencias e montado e injetado, mantendo dominio e use cases
ignorantes quanto a Flask e SQLite. Trocar SQLite por outro banco se
resume a trocar as implementacoes instanciadas aqui (Open/Closed).
"""
from flask import Flask, render_template

from app.routes.task_list_routes import make_task_list_blueprint
from app.routes.task_routes import make_task_blueprint
from infra.db.database import Database
from infra.repositories.task_list_repository_sqlite import (
    SqliteTaskListRepository,
)
from infra.repositories.task_repository_sqlite import SqliteTaskRepository


def create_app(db_path: str = "todo.db") -> Flask:
    app = Flask(__name__)

    database = Database(db_path)
    list_repository = SqliteTaskListRepository(database)
    task_repository = SqliteTaskRepository(database)

    app.register_blueprint(
        make_task_list_blueprint(list_repository, task_repository)
    )
    app.register_blueprint(
        make_task_blueprint(task_repository, list_repository)
    )

    @app.get("/")
    def index():
        return render_template("index.html")

    return app

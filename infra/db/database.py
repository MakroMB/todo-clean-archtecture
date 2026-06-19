"""Gerenciamento de conexao e esquema do banco SQLite."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS task_lists (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS tasks (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    list_id     INTEGER NOT NULL,
    title       TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    priority    TEXT NOT NULL,
    status      TEXT NOT NULL,
    due_date    TEXT,
    created_at  TEXT NOT NULL,
    FOREIGN KEY (list_id) REFERENCES task_lists (id) ON DELETE CASCADE
);
"""


class Database:
    """Fornece conexoes SQLite e garante a criacao do esquema."""

    def __init__(self, db_path: str = "todo.db") -> None:
        self._db_path = db_path
        self._init_schema()

    def connect(self) -> sqlite3.Connection:
        """Abre uma conexao com row_factory e chaves estrangeiras ON."""
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _init_schema(self) -> None:
        with self.connect() as conn:
            conn.executescript(SCHEMA)

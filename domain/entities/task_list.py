"""Entidade TaskList: uma lista que agrupa tarefas por contexto."""
from datetime import datetime, timezone
from typing import Optional

MAX_NOME = 80


class TaskList:
    """Representa uma lista de tarefas.

    Concentra as regras de negocio relativas a uma lista (validacao
    de nome, renomeacao) sem qualquer dependencia de framework ou
    de mecanismo de persistencia.
    """

    def __init__(
        self,
        name: str,
        description: str = "",
        id: Optional[int] = None,
        created_at: Optional[datetime] = None,
    ) -> None:
        self._validate_name(name)
        self.id = id
        self.name = name.strip()
        self.description = description.strip()
        self.created_at = created_at or datetime.now(timezone.utc)

    @staticmethod
    def _validate_name(name: str) -> None:
        if not name or not name.strip():
            raise ValueError("O nome da lista nao pode ser vazio.")
        if len(name.strip()) > MAX_NOME:
            raise ValueError(
                f"O nome da lista nao pode exceder {MAX_NOME} caracteres."
            )

    def rename(self, new_name: str) -> None:
        """Renomeia a lista aplicando as mesmas regras de validacao."""
        self._validate_name(new_name)
        self.name = new_name.strip()

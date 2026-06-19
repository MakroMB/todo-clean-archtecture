"""Entidade Task: a unidade central de trabalho do dominio."""
from datetime import date, datetime, timezone
from typing import Optional

from domain.value_objects.priority import Priority
from domain.value_objects.status import Status

MAX_TITULO = 120


class Task:
    """Representa uma tarefa pertencente a uma lista.

    A entidade e responsavel por garantir suas proprias invariantes
    (titulo valido, transicoes de estado coerentes) e por expor regras
    de negocio puras como `is_overdue` e `mark_as_done`. Nao conhece
    Flask, SQLite nem qualquer detalhe de infraestrutura.
    """

    def __init__(
        self,
        title: str,
        list_id: int,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        due_date: Optional[date] = None,
        status: Status = Status.PENDING,
        id: Optional[int] = None,
        created_at: Optional[datetime] = None,
    ) -> None:
        self._validate_title(title)
        self.id = id
        self.title = title.strip()
        self.description = description.strip()
        self.list_id = list_id
        self.priority = priority
        self.due_date = due_date
        self.status = status
        self.created_at = created_at or datetime.now(timezone.utc)

    @staticmethod
    def _validate_title(title: str) -> None:
        if not title or not title.strip():
            raise ValueError("O titulo da tarefa nao pode ser vazio.")
        if len(title.strip()) > MAX_TITULO:
            raise ValueError(
                f"O titulo nao pode exceder {MAX_TITULO} caracteres."
            )

    def mark_as_done(self) -> None:
        """Conclui a tarefa, impedindo conclusao duplicada."""
        if self.status == Status.DONE:
            raise ValueError("A tarefa ja esta concluida.")
        self.status = Status.DONE

    def start(self) -> None:
        """Move a tarefa para o estado 'em andamento'."""
        if self.status == Status.DONE:
            raise ValueError("Uma tarefa concluida nao pode ser reiniciada.")
        self.status = Status.IN_PROGRESS

    def reopen(self) -> None:
        """Reabre a tarefa, voltando-a para pendente."""
        self.status = Status.PENDING

    def is_overdue(self, reference_date: Optional[date] = None) -> bool:
        """Indica se a tarefa esta atrasada na data de referencia.

        Tarefas sem prazo ou ja concluidas nunca estao atrasadas.
        """
        reference = reference_date or date.today()
        if self.due_date is None or self.status == Status.DONE:
            return False
        return self.due_date < reference

    def update_details(
        self,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None,
        due_date: Optional[date] = None,
    ) -> None:
        """Atualiza atributos editaveis preservando as invariantes."""
        if title is not None:
            self._validate_title(title)
            self.title = title.strip()
        if description is not None:
            self.description = description.strip()
        if priority is not None:
            self.priority = priority
        if due_date is not None:
            self.due_date = due_date

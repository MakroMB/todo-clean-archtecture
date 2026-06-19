"""Value object que representa o estado de uma tarefa."""
from enum import Enum


class Status(Enum):
    """Estados possíveis de uma tarefa no ciclo de vida."""

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    DONE = "done"

    @classmethod
    def from_value(cls, value: str) -> "Status":
        """Constrói um Status a partir de sua representação textual.

        Levanta ValueError caso o valor seja inválido, mantendo a
        validação centralizada no próprio value object.
        """
        try:
            return cls(value)
        except ValueError as exc:
            validos = ", ".join(s.value for s in cls)
            raise ValueError(
                f"Status invalido: '{value}'. Use um de: {validos}."
            ) from exc

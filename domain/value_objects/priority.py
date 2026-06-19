"""Value object que representa a prioridade de uma tarefa."""
from enum import Enum


class Priority(Enum):
    """Niveis de prioridade aplicaveis a uma tarefa."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    @classmethod
    def from_value(cls, value: str) -> "Priority":
        """Constroi uma Priority a partir de sua representacao textual."""
        try:
            return cls(value)
        except ValueError as exc:
            validos = ", ".join(p.value for p in cls)
            raise ValueError(
                f"Prioridade invalida: '{value}'. Use uma de: {validos}."
            ) from exc

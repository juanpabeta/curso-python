"""Entidad pura de una interacción."""

from dataclasses import dataclass
from datetime import datetime

from app.interactions.rules import InteractionKind


@dataclass(frozen=True)
class Interaction:
    """Registro inmutable de contacto con un cliente."""

    id: int
    client_id: int
    author_id: int
    kind: InteractionKind
    content: str
    created_at: datetime


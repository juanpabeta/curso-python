"""Puerto de persistencia para el historial de interacciones."""

from datetime import datetime
from typing import Protocol

from app.interactions.entities import Interaction
from app.interactions.rules import InteractionKind


class InteractionRepository(Protocol):
    """Operaciones de persistencia de interacciones."""

    def add(
        self,
        client_id: int,
        author_id: int,
        kind: InteractionKind,
        content: str,
        created_at: datetime,
    ) -> Interaction:
        """Guarda una interacción."""

    def list_by_client(self, client_id: int) -> list[Interaction]:
        """Lista interacciones de más reciente a más antigua."""


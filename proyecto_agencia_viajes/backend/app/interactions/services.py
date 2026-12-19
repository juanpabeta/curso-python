"""Casos de uso de interacciones."""
from datetime import datetime
from app.core.domain_error import NotFoundError, ValidationError
from app.interactions.rules import InteractionKind


def record_interaction(repository, clients, client_id: int, author_id: int, kind: InteractionKind, content: str, now: datetime):
    """Agrega una interacción append-only."""
    if clients.get(client_id) is None:
        raise NotFoundError("No se encontró el cliente.")
    if not content.strip():
        raise ValidationError("El contenido de la interacción es obligatorio.")
    return repository.add(client_id, author_id, kind, content.strip(), now)


def list_interactions(repository, clients, client_id: int):
    """Lista las interacciones más recientes primero."""
    if clients.get(client_id) is None:
        raise NotFoundError("No se encontró el cliente.")
    return repository.list_by_client(client_id)

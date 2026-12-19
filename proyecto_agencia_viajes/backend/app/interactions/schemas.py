"""Esquemas de interacción y borradores."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.core.constants import MAX_INTERACTION_CONTENT_LENGTH
from app.interactions.rules import InteractionKind


class InteractionCreate(BaseModel):
    """Datos para registrar una interacción."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    kind: InteractionKind
    content: str = Field(min_length=1, max_length=MAX_INTERACTION_CONTENT_LENGTH)


class InteractionRead(BaseModel):
    """Campos de historial visibles para el frontend."""

    id: int
    client_id: int
    kind: InteractionKind
    content: str
    author_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


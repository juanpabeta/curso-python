"""Esquemas de entrada y salida para recordatorios."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class ReminderCreate(BaseModel):
    """Campos para programar un recordatorio."""

    model_config = ConfigDict(extra="forbid")

    client_id: int = Field(gt=0)
    due_date: date
    inquiry_id: int | None = Field(default=None, gt=0)


class ReminderRead(BaseModel):
    """Datos de seguimiento que necesita el frontend."""

    id: int
    client_id: int
    inquiry_id: int | None
    due_date: date
    done: bool
    done_at: datetime | None

    model_config = ConfigDict(from_attributes=True)


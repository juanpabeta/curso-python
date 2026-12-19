"""Entidad pura de un recordatorio."""

from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class Reminder:
    """Tarea de seguimiento asociada a un cliente y opcionalmente a una consulta."""

    id: int
    client_id: int
    inquiry_id: int | None
    due_date: date
    done: bool
    done_at: datetime | None


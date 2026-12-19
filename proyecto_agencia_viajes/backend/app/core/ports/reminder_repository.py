"""Puerto de persistencia para recordatorios."""

from datetime import date, datetime
from typing import Protocol

from app.reminders.entities import Reminder


class ReminderRepository(Protocol):
    """Operaciones de persistencia de recordatorios."""

    def add(
        self,
        client_id: int,
        inquiry_id: int | None,
        due_date: date,
    ) -> Reminder:
        """Programa un recordatorio."""

    def get(self, reminder_id: int) -> Reminder | None:
        """Busca un recordatorio por identificador."""

    def list_due(self, today: date) -> list[Reminder]:
        """Lista vencidos y del día que aún están pendientes."""

    def complete(self, reminder_id: int, done_at: datetime) -> Reminder:
        """Marca el recordatorio como completado."""

    def inquiry_client_id(self, inquiry_id: int) -> int | None:
        """Devuelve el cliente de la consulta enlazada."""


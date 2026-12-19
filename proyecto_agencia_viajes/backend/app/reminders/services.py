"""Casos de uso de recordatorios."""
from datetime import date, datetime
from app.core.domain_error import ConflictError, NotFoundError, ValidationError


def schedule_reminder(repository, clients, inquiries, client_id, inquiry_id, due_date: date):
    """Programa un recordatorio verificando sus relaciones."""
    if clients.get(client_id) is None:
        raise NotFoundError("No se encontró el cliente.")
    if inquiry_id is not None:
        inquiry = inquiries.get(inquiry_id)
        if inquiry is None:
            raise NotFoundError("No se encontró la consulta.")
        if inquiry.client_id != client_id:
            raise ValidationError("La consulta no pertenece al cliente.")
    return repository.add(client_id, inquiry_id, due_date)


def list_due_reminders(repository, today: date):
    """Lista recordatorios vencidos y de hoy."""
    return repository.due(today)


def complete_reminder(repository, reminder_id: int, done_at: datetime):
    """Marca un recordatorio pendiente como realizado."""
    row = repository.get(reminder_id)
    if row is None:
        raise NotFoundError("No se encontró el recordatorio.")
    if row.done:
        raise ConflictError("El recordatorio ya está realizado.")
    return repository.complete(reminder_id, done_at)

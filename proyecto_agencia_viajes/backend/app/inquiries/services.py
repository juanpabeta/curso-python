"""Casos de uso de consultas."""
from datetime import date, datetime, timedelta
from app.core.domain_error import NotFoundError, ValidationError
from app.inquiries.rules import InquiryStage, advance_stage


def open_inquiry(repository, clients, client_id, destination, tentative_date, created_at: datetime):
    """Abre una consulta en NEW."""
    if clients.get(client_id) is None:
        raise NotFoundError("No se encontró el cliente.")
    if not destination.strip():
        raise ValidationError("El destino es obligatorio.")
    return repository.add(client_id, destination.strip(), tentative_date, created_at)


def list_inquiries(repository):
    """Lista consultas por creación descendente."""
    return repository.list()


def advance_inquiry(repository, inquiry_id, target: InquiryStage, now: datetime):
    """Aplica una transición válida."""
    inquiry = repository.get(inquiry_id)
    if inquiry is None:
        raise NotFoundError("No se encontró la consulta.")
    return repository.update_stage(inquiry_id, advance_stage(inquiry.stage, target), now)


def list_inquiries_without_contact(repository, clock, days: int):
    """Lista consultas activas sin contacto reciente."""
    return repository.list_without_contact(clock.now() - timedelta(days=days))

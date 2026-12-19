"""Casos de uso de clientes y acompañantes."""
from datetime import datetime
from app.core.domain_error import NotFoundError, ValidationError


def register_client(repository, full_name, phone, email, created_at: datetime):
    """Registra un cliente validado."""
    name, normalized_phone = full_name.strip(), phone.strip()
    if not name or not normalized_phone:
        raise ValidationError("El nombre y el teléfono son obligatorios.")
    return repository.add(name, normalized_phone, email, created_at)


def search_clients(repository, query=None):
    """Busca clientes por nombre o teléfono."""
    return repository.list(query.strip() if query else None)


def update_client(repository, client_id, changes):
    """Actualiza los campos enviados de un cliente."""
    if "full_name" in changes and not changes["full_name"].strip():
        raise ValidationError("El nombre es obligatorio.")
    if "phone" in changes and not changes["phone"].strip():
        raise ValidationError("El teléfono es obligatorio.")
    row = repository.update(client_id, changes)
    if row is None:
        raise NotFoundError("No se encontró el cliente.")
    return row


def add_companion(repository, client_id, full_name, relationship):
    """Agrega un acompañante a un cliente existente."""
    if repository.get(client_id) is None:
        raise NotFoundError("No se encontró el cliente.")
    if not full_name.strip() or not relationship.strip():
        raise ValidationError("El nombre y el parentesco son obligatorios.")
    return repository.add_companion(client_id, full_name.strip(), relationship.strip())


def list_companions(repository, client_id):
    """Lista acompañantes de un cliente."""
    if repository.get(client_id) is None:
        raise NotFoundError("No se encontró el cliente.")
    return repository.list_companions(client_id)


def get_client(repository, client_id):
    """Obtiene un cliente por id."""
    row = repository.get(client_id)
    if row is None:
        raise NotFoundError("No se encontró el cliente.")
    return row

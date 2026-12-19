"""Caso de uso de creación de usuarios."""
from app.core.config import Settings
from app.core.constants import MAX_PASSWORD_BYTES
from app.core.domain_error import ConflictError, ValidationError
from app.core.security import hash_password


def create_user(repository, username: str, password: str, settings: Settings, full_name: str = ""):
    """Crea un usuario local sin endpoint público."""
    normalized = username.strip()
    if not 3 <= len(normalized) <= 100:
        raise ValidationError("El usuario debe tener entre 3 y 100 caracteres.")
    if len(password.encode("utf-8")) > MAX_PASSWORD_BYTES or len(password) < 8:
        raise ValidationError("La contraseña no cumple la longitud permitida.")
    if repository.get_by_username(normalized) is not None:
        raise ConflictError("Ya existe una cuenta con ese usuario.")
    return repository.add(normalized, hash_password(password, settings), full_name.strip())

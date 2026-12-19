"""Validaciones puras de clientes."""

from app.core.domain_error import ValidationError


def required_text(value: str, field_name: str) -> str:
    """Normaliza texto obligatorio y valida que no quede vacío."""
    normalized = value.strip()
    if not normalized:
        raise ValidationError(f"{field_name} es obligatorio.")
    return normalized


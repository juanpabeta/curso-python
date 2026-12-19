"""Valores y reglas puras de interacciones."""

from enum import Enum


class InteractionKind(str, Enum):
    """Tipos de interacción registrados en el CRM."""

    CALL = "CALL"
    MESSAGE = "MESSAGE"
    EMAIL = "EMAIL"
    VISIT = "VISIT"
    NOTE = "NOTE"


"""Entidades puras del dominio de clientes."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Client:
    """Cliente de la agencia."""

    id: int
    full_name: str
    phone: str
    email: str | None
    created_at: datetime


@dataclass(frozen=True)
class Companion:
    """Acompañante asociado a un cliente."""

    id: int
    client_id: int
    full_name: str
    relationship: str


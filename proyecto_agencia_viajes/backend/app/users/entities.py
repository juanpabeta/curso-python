"""Entidad pura de cuenta de acceso."""

from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """Cuenta con hash interno que no se expone en la API."""

    id: int
    username: str
    password_hash: str
    is_active: bool


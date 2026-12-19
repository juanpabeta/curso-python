"""Resultado privado del inicio de sesión."""

from dataclasses import dataclass

from app.users.entities import User


@dataclass(frozen=True)
class LoginResult:
    """Cuenta autenticada y token que se escribirá en cookie."""

    user: User
    access_token: str


"""Casos de uso de autenticación con JWT en cookie."""

import secrets

from app.auth.entities import LoginResult
from app.core.config import Settings
from app.core.domain_error import AuthenticationError
from app.core.ports.user_repository import UserRepository
from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)
from app.users.entities import User


class AuthService:
    """Autentica cuentas y valida sesiones stateless."""

    def __init__(self, repository: UserRepository, settings: Settings) -> None:
        """Prepara el almacén y la configuración de seguridad."""
        self.repository = repository
        self.settings = settings
        self._dummy_hash = hash_password(secrets.token_urlsafe(24), settings)

    def login_user(self, username: str, password: str) -> LoginResult:
        """Devuelve una sesión o el mismo error para usuario y clave inválidos."""
        user = self.repository.get_by_username(username.strip())
        stored_hash = user.password_hash if user is not None else self._dummy_hash
        password_matches = verify_password(password, stored_hash)
        if user is None or not user.is_active or not password_matches:
            raise AuthenticationError()
        token = create_access_token(str(user.id), self.settings)
        return LoginResult(user, token)

    def get_authenticated_user(self, token: str | None) -> User:
        """Valida la cookie y carga una cuenta todavía activa."""
        if not token:
            raise AuthenticationError("La sesión no es válida.")
        subject = decode_access_token(token, self.settings)
        user = self.repository.get_by_id(int(subject))
        if user is None or not user.is_active:
            raise AuthenticationError("La sesión no es válida.")
        return user


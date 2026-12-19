"""Funciones criptográficas para contraseñas y tokens de acceso."""

from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from jwt import PyJWTError

from app.core.config import Settings
from app.core.constants import JWT_AUDIENCE, JWT_ISSUER
from app.core.domain_error import AuthenticationError


def hash_password(password: str, settings: Settings) -> str:
    """Calcula un hash bcrypt para una contraseña válida en bytes."""
    encoded = password.encode("utf-8")
    if len(encoded) > 72:
        raise ValueError("La contraseña supera el límite de bcrypt.")
    return bcrypt.hashpw(encoded, bcrypt.gensalt(rounds=settings.bcrypt_rounds)).decode("ascii")


def verify_password(password: str, password_hash: str) -> bool:
    """Compara una contraseña con un hash bcrypt."""
    encoded = password.encode("utf-8")
    if len(encoded) > 72:
        return False
    try:
        return bcrypt.checkpw(encoded, password_hash.encode("ascii"))
    except (ValueError, TypeError):
        return False


def create_access_token(subject: str, settings: Settings, issued_at: datetime | None = None) -> str:
    """Firma un JWT con emisor, audiencia y expiración explícitos."""
    now = issued_at or datetime.now(timezone.utc)
    expires_at = now + timedelta(minutes=settings.jwt_expiration)
    return jwt.encode(
        {"sub": subject, "iss": JWT_ISSUER, "aud": JWT_AUDIENCE, "iat": now, "exp": expires_at},
        settings.jwt_secret.get_secret_value(),
        algorithm="HS256",
    )


def decode_access_token(token: str, settings: Settings) -> str:
    """Valida firma y claims antes de devolver el identificador del usuario."""
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret.get_secret_value(),
            algorithms=["HS256"],
            issuer=JWT_ISSUER,
            audience=JWT_AUDIENCE,
            options={"require": ["sub", "iat", "exp", "iss", "aud"]},
        )
        subject = payload.get("sub")
        if not isinstance(subject, str) or not subject.isdecimal():
            raise AuthenticationError("La sesión no es válida.")
        return subject
    except PyJWTError as error:
        raise AuthenticationError("La sesión no es válida.") from error


"""Esquemas de autenticación sin campos internos."""

from pydantic import BaseModel, ConfigDict, Field

from app.core.constants import MAX_PASSWORD_BYTES, MIN_PASSWORD_LENGTH


class LoginRequest(BaseModel):
    """Credenciales enviadas durante el inicio de sesión."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    username: str = Field(min_length=1, max_length=100)
    password: str = Field(min_length=MIN_PASSWORD_LENGTH, max_length=MAX_PASSWORD_BYTES)


class UserSession(BaseModel):
    """Respuesta mínima de sesión autenticada."""

    id: int
    username: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


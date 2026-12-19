"""Esquemas seguros de cuentas de usuario."""

from pydantic import BaseModel, ConfigDict, Field

from app.core.constants import MAX_PASSWORD_BYTES, MIN_PASSWORD_LENGTH


class UserCreate(BaseModel):
    """Datos privados para crear una cuenta desde el script."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    username: str = Field(min_length=3, max_length=100)
    password: str = Field(min_length=MIN_PASSWORD_LENGTH, max_length=MAX_PASSWORD_BYTES)


class UserRead(BaseModel):
    """Campos de cuenta que puede leer el frontend."""

    id: int
    username: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


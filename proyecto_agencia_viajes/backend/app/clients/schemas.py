"""Esquemas de entrada y salida de clientes."""

from datetime import datetime
from typing import Self

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

from app.core.constants import (
    MAX_EMAIL_LENGTH,
    MAX_NAME_LENGTH,
    MAX_PHONE_LENGTH,
    MAX_RELATIONSHIP_LENGTH,
)


class InputSchema(BaseModel):
    """Base estricta de esquemas de entrada."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class ClientCreate(InputSchema):
    """Campos para registrar un cliente."""

    full_name: str = Field(min_length=1, max_length=MAX_NAME_LENGTH)
    phone: str = Field(min_length=1, max_length=MAX_PHONE_LENGTH)
    email: EmailStr | None = Field(default=None, max_length=MAX_EMAIL_LENGTH)


class ClientUpdate(InputSchema):
    """Campos opcionales para actualizar un cliente."""

    full_name: str | None = Field(default=None, min_length=1, max_length=MAX_NAME_LENGTH)
    phone: str | None = Field(default=None, min_length=1, max_length=MAX_PHONE_LENGTH)
    email: EmailStr | None = Field(default=None, max_length=MAX_EMAIL_LENGTH)

    @model_validator(mode="after")
    def require_at_least_one_change(self) -> Self:
        """Rechaza PATCH vacío y nulidad de campos obligatorios."""
        if not self.model_fields_set:
            raise ValueError("Envía al menos un campo para actualizar.")
        if "full_name" in self.model_fields_set and self.full_name is None:
            raise ValueError("El nombre no puede ser nulo.")
        if "phone" in self.model_fields_set and self.phone is None:
            raise ValueError("El teléfono no puede ser nulo.")
        return self


class ClientRead(BaseModel):
    """Campos del cliente expuestos al frontend."""

    id: int
    full_name: str
    phone: str
    email: EmailStr | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CompanionCreate(InputSchema):
    """Campos para agregar un acompañante."""

    full_name: str = Field(min_length=1, max_length=MAX_NAME_LENGTH)
    relationship: str = Field(min_length=1, max_length=MAX_RELATIONSHIP_LENGTH)


class CompanionRead(BaseModel):
    """Datos públicos del acompañante."""

    id: int
    client_id: int
    full_name: str
    relationship: str

    model_config = ConfigDict(from_attributes=True)


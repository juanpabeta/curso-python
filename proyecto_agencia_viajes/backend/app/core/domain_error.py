"""Errores de dominio traducidos por el manejador HTTP central."""

from dataclasses import dataclass


@dataclass(eq=False)
class DomainError(Exception):
    """Error de negocio con un mensaje público seguro."""

    message: str
    code: str


class NotFoundError(DomainError):
    """Representa un recurso que no existe."""

    def __init__(self, message: str = "No se encontró el recurso.") -> None:
        super().__init__(message, "NOT_FOUND")


class ConflictError(DomainError):
    """Representa una transición o acción en conflicto."""

    def __init__(self, message: str = "La operación entra en conflicto con el estado actual.") -> None:
        super().__init__(message, "CONFLICT")


class AuthenticationError(DomainError):
    """Representa una autenticación inválida."""

    def __init__(self, message: str = "Usuario o contraseña incorrectos.") -> None:
        super().__init__(message, "UNAUTHORIZED")


class ValidationError(DomainError):
    """Representa una entrada que incumple reglas de negocio."""

    def __init__(self, message: str = "Los datos enviados no son válidos.") -> None:
        super().__init__(message, "VALIDATION_ERROR")


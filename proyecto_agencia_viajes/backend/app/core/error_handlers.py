"""Manejadores HTTP centralizados sin revelar detalles internos."""

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from app.core.domain_error import (
    AuthenticationError,
    ConflictError,
    NotFoundError,
    ValidationError,
)

logger = logging.getLogger("itinera")


def _validation_message(error_type: str) -> str:
    """Traduce categorías de validación a mensajes seguros en español."""
    messages = {
        "missing": "Este campo es obligatorio.",
        "string_too_short": "El texto es demasiado corto.",
        "string_too_long": "El texto es demasiado largo.",
        "value_error": "El valor no tiene un formato válido.",
        "int_parsing": "El valor debe ser un número entero.",
        "date_from_datetime_parsing": "La fecha no tiene un formato válido.",
        "datetime_from_date_parsing": "La fecha y hora no tienen un formato válido.",
    }
    return messages.get(error_type, "El valor enviado no es válido.")


def register_error_handlers(app: FastAPI) -> None:
    """Registra todos los errores públicos en un solo lugar."""

    @app.exception_handler(NotFoundError)
    async def not_found_handler(_: Request, error: NotFoundError) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": error.message, "code": error.code})

    @app.exception_handler(ConflictError)
    async def conflict_handler(_: Request, error: ConflictError) -> JSONResponse:
        return JSONResponse(status_code=409, content={"detail": error.message, "code": error.code})

    @app.exception_handler(AuthenticationError)
    async def authentication_handler(_: Request, error: AuthenticationError) -> JSONResponse:
        return JSONResponse(
            status_code=401,
            headers={"WWW-Authenticate": "Cookie"},
            content={"detail": error.message, "code": error.code},
        )

    @app.exception_handler(ValidationError)
    async def domain_validation_handler(_: Request, error: ValidationError) -> JSONResponse:
        return JSONResponse(status_code=422, content={"detail": error.message, "code": error.code})

    @app.exception_handler(RequestValidationError)
    async def request_validation_handler(_: Request, error: RequestValidationError) -> JSONResponse:
        details = [
            {
                "field": ".".join(str(part) for part in item["loc"] if part not in {"body", "query", "path"}),
                "message": _validation_message(str(item["type"])),
            }
            for item in error.errors()
        ]
        return JSONResponse(
            status_code=422,
            content={
                "detail": "Los datos enviados no son válidos.",
                "code": "VALIDATION_ERROR",
                "errors": details,
            },
        )

    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(_: Request, __: IntegrityError) -> JSONResponse:
        return JSONResponse(
            status_code=409,
            content={"detail": "La operación no puede completarse por una relación existente.", "code": "CONFLICT"},
        )

    @app.exception_handler(Exception)
    async def unexpected_error_handler(_: Request, error: Exception) -> JSONResponse:
        logger.exception("Error interno no controlado", exc_info=error)
        return JSONResponse(
            status_code=500,
            content={"detail": "Ocurrió un error interno.", "code": "INTERNAL_ERROR"},
        )


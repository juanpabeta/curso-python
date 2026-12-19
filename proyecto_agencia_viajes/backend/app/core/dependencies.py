"""Resolución de servicios y sesiones por solicitud."""

from collections.abc import Callable
from typing import TypeVar, cast

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.core.database import get_db

ServiceType = TypeVar("ServiceType")


def service_dependency(name: str) -> Callable[..., ServiceType]:
    """Construye una dependencia tipada que usa la fábrica conectada en main.py."""

    def resolve(
        request: Request,
        session: Session = Depends(get_db),
    ) -> ServiceType:
        factories: dict[str, Callable[[Session], object]] = request.app.state.service_factories
        return cast(ServiceType, factories[name](session))

    return resolve


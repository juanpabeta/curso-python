"""Configuración SQLAlchemy y ciclo de vida de sesiones."""

from collections.abc import Generator
from typing import TYPE_CHECKING

from fastapi import Request
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

if TYPE_CHECKING:
    from sqlalchemy.engine import Engine


class Base(DeclarativeBase):
    """Base declarativa de todos los modelos ORM."""


engine: Engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionFactory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def get_db(request: Request) -> Generator[Session, None, None]:
    """Entrega una sesión SQLAlchemy por solicitud."""
    factory: sessionmaker[Session] = request.app.state.session_factory
    with factory() as session:
        yield session


def register_models() -> None:
    """Importa modelos para que Alembic descubra todas las tablas."""
    from app.clients import models as _clients
    from app.inquiries import models as _inquiries
    from app.interactions import models as _interactions
    from app.reminders import models as _reminders
    from app.users import models as _users

    del _clients, _inquiries, _interactions, _reminders, _users

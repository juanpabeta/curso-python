"""Puerto de persistencia para cuentas de usuario."""

from typing import Protocol

from app.users.entities import User


class UserRepository(Protocol):
    """Operaciones de persistencia de cuentas."""

    def get_by_username(self, username: str) -> User | None:
        """Busca por nombre de usuario."""

    def get_by_id(self, user_id: int) -> User | None:
        """Busca por identificador."""

    def add(self, username: str, password_hash: str) -> User:
        """Crea una cuenta activa."""


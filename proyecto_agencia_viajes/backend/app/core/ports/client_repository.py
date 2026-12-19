"""Puerto de persistencia para clientes y acompañantes."""

from datetime import datetime
from typing import Protocol

from app.clients.entities import Client, Companion


class ClientRepository(Protocol):
    """Operaciones de persistencia de clientes."""

    def add(self, full_name: str, phone: str, email: str | None, created_at: datetime) -> Client:
        """Crea un cliente."""

    def get(self, client_id: int) -> Client | None:
        """Busca un cliente por identificador."""

    def exists(self, client_id: int) -> bool:
        """Comprueba que un cliente existe."""

    def list(self, query: str | None = None) -> list[Client]:
        """Busca clientes por nombre o teléfono."""

    def update(self, client_id: int, changes: dict[str, object]) -> Client | None:
        """Actualiza solo los campos indicados."""

    def list_companions(self, client_id: int) -> list[Companion]:
        """Lista los acompañantes de un cliente."""

    def add_companion(self, client_id: int, full_name: str, relationship: str) -> Companion:
        """Crea un acompañante para un cliente."""


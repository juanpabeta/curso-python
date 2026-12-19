"""Puerto de lectura para informes."""

from datetime import date, datetime
from typing import Protocol

from app.clients.entities import Client


class ReportRepository(Protocol):
    """Consultas agregadas de solo lectura."""

    def monthly_inquiry_counts(self, year: int) -> dict[int, int]:
        """Cuenta consultas creadas por mes del año."""

    def conversion_counts(self, start: datetime, end: datetime) -> tuple[int, int]:
        """Cuenta cierres WON y LOST dentro de un periodo."""

    def inactive_clients(self, cutoff: datetime) -> list[Client]:
        """Lista clientes sin interacciones desde la fecha indicada."""


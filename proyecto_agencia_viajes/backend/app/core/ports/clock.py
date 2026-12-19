"""Puerto para obtener fechas y horas."""

from datetime import date, datetime
from typing import Protocol


class Clock(Protocol):
    """Abstracción del reloj usada por servicios de negocio."""

    def now(self) -> datetime:
        """Devuelve la hora actual con zona horaria."""

    def today(self) -> date:
        """Devuelve la fecha actual."""


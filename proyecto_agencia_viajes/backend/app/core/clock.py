"""Reloj del sistema para inyectar fechas deterministas en servicios."""

from datetime import date, datetime, timezone


class SystemClock:
    """Provee la fecha y hora UTC actuales."""

    def now(self) -> datetime:
        """Devuelve la hora actual en UTC."""
        return datetime.now(timezone.utc)

    def today(self) -> date:
        """Devuelve la fecha actual según UTC."""
        return self.now().date()


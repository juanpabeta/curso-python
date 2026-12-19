"""Casos de uso de reportes."""
from datetime import date, datetime, time, timedelta, timezone
from app.core.domain_error import ValidationError


def monthly_inquiry_report(repository, year: int):
    """Devuelve conteos de enero a diciembre."""
    if year < 2000 or year > date.today().year + 1:
        raise ValidationError("El año solicitado no es válido.")
    counts = repository.monthly(year)
    return {"year": year, "months": [{"month": month, "count": counts.get(month, 0)} for month in range(1, 13)]}


def conversion_report(repository, date_from, date_to):
    """Calcula porcentaje de consultas ganadas sobre cierres."""
    if date_from > date_to:
        raise ValidationError("date_from no puede ser posterior a date_to.")
    start = datetime.combine(date_from, time.min, tzinfo=timezone.utc)
    end = datetime.combine(date_to + timedelta(days=1), time.min, tzinfo=timezone.utc)
    won, lost = repository.conversion(start, end)
    return {"date_from": date_from, "date_to": date_to, "won": won, "lost": lost, "conversion_rate": won / (won + lost) * 100 if won + lost else 0}


def inactive_clients_report(repository, months: int):
    """Lista clientes sin contacto en el periodo configurado."""
    cutoff = datetime.now(timezone.utc) - timedelta(days=months * 30)
    return repository.inactive_clients(cutoff)

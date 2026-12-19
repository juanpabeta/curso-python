"""Cálculos puros para informes."""

import calendar
from datetime import date

from app.core.domain_error import ValidationError


def conversion_rate(won: int, lost: int) -> float:
    """Calcula la proporción de consultas ganadas sobre todos los cierres."""
    total_closed = won + lost
    return won / total_closed if total_closed else 0.0


def subtract_months(value: date, months: int) -> date:
    """Resta meses de calendario y ajusta al último día del mes destino."""
    if months < 1:
        raise ValidationError("El número de meses debe ser positivo.")
    month_index = value.year * 12 + value.month - 1 - months
    target_year, zero_based_month = divmod(month_index, 12)
    target_month = zero_based_month + 1
    target_day = min(value.day, calendar.monthrange(target_year, target_month)[1])
    return date(target_year, target_month, target_day)


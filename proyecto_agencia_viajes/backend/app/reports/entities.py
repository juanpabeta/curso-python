"""Resultados inmutables de informes."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class MonthlyCount:
    """Conteo de consultas para un mes."""

    month: int
    count: int


@dataclass(frozen=True)
class MonthlyInquiryReport:
    """Conteos mensuales de un año."""

    year: int
    months: list[MonthlyCount]


@dataclass(frozen=True)
class ConversionReport:
    """Conteos y proporción de cierres en un rango."""

    date_from: date
    date_to: date
    won: int
    lost: int
    conversion_rate: float


"""Esquemas de consultas y etapas."""

from datetime import date, datetime
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, computed_field, model_validator

from app.core.constants import MAX_DESTINATION_LENGTH
from app.inquiries.rules import InquiryStage, allowed_next_stages


class InquiryCreate(BaseModel):
    """Campos para abrir una consulta; la etapa comienza en NEW."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    client_id: int = Field(gt=0)
    destination: str = Field(min_length=1, max_length=MAX_DESTINATION_LENGTH)
    tentative_date: date | None = None


class InquiryStageChange(BaseModel):
    """Etapa destino de una transición."""

    model_config = ConfigDict(extra="forbid")

    stage: InquiryStage


class InquiryRead(BaseModel):
    """Consulta con las transiciones permitidas."""

    id: int
    client_id: int
    destination: str
    tentative_date: date | None
    stage: InquiryStage
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def next_stages(self) -> list[InquiryStage]:
        """Expone las opciones permitidas desde la etapa actual."""
        return list(allowed_next_stages(self.stage))


class MonthlyCount(BaseModel):
    """Conteo de consultas para un mes."""

    month: int
    count: int


class MonthlyInquiryReport(BaseModel):
    """Conteos del año solicitado, incluido cada mes sin resultados."""

    year: int
    months: list[MonthlyCount]


class ConversionReport(BaseModel):
    """Conversión y volumen de cierres de un periodo."""

    date_from: date
    date_to: date
    won: int
    lost: int
    conversion_rate: float

    @model_validator(mode="after")
    def valid_period(self) -> Self:
        """Mantiene el intervalo informado en orden cronológico."""
        if self.date_from > self.date_to:
            raise ValueError("date_from no puede ser posterior a date_to.")
        return self


class DateRangeQuery(BaseModel):
    """Rango validado de fechas para informes."""

    date_from: date
    date_to: date

    @model_validator(mode="after")
    def valid_period(self) -> Self:
        """Exige una fecha inicial no posterior a la final."""
        if self.date_from > self.date_to:
            raise ValueError("date_from no puede ser posterior a date_to.")
        return self


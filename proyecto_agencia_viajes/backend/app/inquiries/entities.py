"""Entidad pura de una consulta de viaje."""

from dataclasses import dataclass
from datetime import date, datetime

from app.inquiries.rules import InquiryStage, allowed_next_stages


@dataclass(frozen=True)
class Inquiry:
    """Consulta abierta por un cliente para un destino."""

    id: int
    client_id: int
    destination: str
    tentative_date: date | None
    stage: InquiryStage
    created_at: datetime
    updated_at: datetime

    @property
    def next_stages(self) -> tuple[InquiryStage, ...]:
        """Presenta únicamente las transiciones válidas."""
        return allowed_next_stages(self.stage)


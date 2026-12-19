"""Puerto de persistencia para consultas."""

from datetime import date, datetime
from typing import Protocol

from app.inquiries.entities import Inquiry
from app.inquiries.rules import InquiryStage


class InquiryRepository(Protocol):
    """Operaciones de persistencia de consultas."""

    def add(
        self,
        client_id: int,
        destination: str,
        tentative_date: date | None,
        created_at: datetime,
    ) -> Inquiry:
        """Abre una consulta en la etapa inicial."""

    def get(self, inquiry_id: int) -> Inquiry | None:
        """Busca una consulta por identificador."""

    def exists(self, inquiry_id: int) -> bool:
        """Comprueba que una consulta existe."""

    def update_stage(
        self,
        inquiry_id: int,
        stage: InquiryStage,
        updated_at: datetime,
    ) -> Inquiry:
        """Persiste la nueva etapa y fecha de actualización."""

    def list(self) -> list[Inquiry]:
        """Lista todas las consultas."""

    def list_without_contact(self, cutoff: datetime) -> list[Inquiry]:
        """Lista consultas activas cuyo cliente lleva tiempo sin contacto."""


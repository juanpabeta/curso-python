"""SQLAlchemy ORM de consultas."""

from datetime import date, datetime, timezone

from sqlalchemy import Date, DateTime, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from app.core.constants import MAX_DESTINATION_LENGTH
from app.core.database import Base
from app.inquiries.rules import InquiryStage


class InquiryModel(Base):
    """Consulta de viaje ligada a un cliente."""

    __tablename__ = "inquiries"
    __table_args__ = (Index("ix_inquiries_stage", "stage"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False
    )
    destination: Mapped[str] = mapped_column(String(MAX_DESTINATION_LENGTH), nullable=False)
    tentative_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    stage: Mapped[InquiryStage] = mapped_column(String(24), default=InquiryStage.NEW, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    client: Mapped["ClientModel"] = relationship(back_populates="inquiries")
    reminders: Mapped[list["ReminderModel"]] = relationship(
        back_populates="inquiry", passive_deletes=True
    )

    @validates("stage")
    def validate_stage(self, _: str, value: InquiryStage | str) -> InquiryStage:
        """Limita la etapa a las cuatro opciones del dominio."""
        return InquiryStage(value)

    @validates("destination")
    def validate_destination(self, _: str, value: str) -> str:
        """Rechaza destinos vacíos."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("El destino es obligatorio.")
        return normalized


from app.clients.models import ClientModel  # noqa: E402,F401
from app.reminders.models import ReminderModel  # noqa: E402,F401
from app.interactions.models import InteractionModel  # noqa: E402,F401
from app.users.models import UserModel  # noqa: E402,F401

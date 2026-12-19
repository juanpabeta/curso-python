"""SQLAlchemy ORM de clientes y acompañantes."""

from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from app.core.constants import MAX_EMAIL_LENGTH, MAX_NAME_LENGTH, MAX_PHONE_LENGTH, MAX_RELATIONSHIP_LENGTH
from app.core.database import Base


class ClientModel(Base):
    """Persistencia de un cliente de la agencia."""

    __tablename__ = "clients"
    __table_args__ = (
        Index("ix_clients_full_name", "full_name"),
        Index("ix_clients_phone", "phone"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(MAX_NAME_LENGTH), nullable=False)
    phone: Mapped[str] = mapped_column(String(MAX_PHONE_LENGTH), nullable=False)
    email: Mapped[str | None] = mapped_column(String(MAX_EMAIL_LENGTH), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    companions: Mapped[list["CompanionModel"]] = relationship(
        back_populates="client", passive_deletes=True
    )
    interactions: Mapped[list["InteractionModel"]] = relationship(
        back_populates="client", passive_deletes=True
    )
    inquiries: Mapped[list["InquiryModel"]] = relationship(
        back_populates="client", passive_deletes=True
    )
    reminders: Mapped[list["ReminderModel"]] = relationship(
        back_populates="client", passive_deletes=True
    )

    @validates("full_name", "phone")
    def validate_required_text(self, _: str, value: str) -> str:
        """Rechaza valores vacíos también al persistir fuera de la API."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("El nombre y el teléfono son obligatorios.")
        return normalized


class CompanionModel(Base):
    """Persistencia de un acompañante de cliente."""

    __tablename__ = "companions"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    full_name: Mapped[str] = mapped_column(String(MAX_NAME_LENGTH), nullable=False)
    relationship_label: Mapped[str] = mapped_column(
        String(MAX_RELATIONSHIP_LENGTH), nullable=False
    )
    client: Mapped[ClientModel] = relationship(back_populates="companions")

    @property
    def relationship(self) -> str:
        """Expose the API name without colliding with SQLAlchemy metadata."""
        return self.relationship_label

    @validates("full_name", "relationship_label")
    def validate_required_text(self, _: str, value: str) -> str:
        """Rechaza nombres y parentescos vacíos."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("El nombre y el parentesco son obligatorios.")
        return normalized

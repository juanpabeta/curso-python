"""SQLAlchemy ORM de interacciones."""

from datetime import datetime, timezone

from sqlalchemy import DateTime, Enum as SqlEnum, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from app.core.constants import MAX_INTERACTION_CONTENT_LENGTH
from app.core.database import Base
from app.interactions.rules import InteractionKind


class InteractionModel(Base):
    """Registro inmutable de contacto con un cliente."""

    __tablename__ = "interactions"
    __table_args__ = (Index("ix_interactions_client_created", "client_id", "created_at"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False
    )
    author_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    kind: Mapped[InteractionKind] = mapped_column(
        SqlEnum(
            InteractionKind,
            name="interaction_kind",
            native_enum=False,
            values_callable=lambda values: [item.value for item in values],
            validate_strings=True,
        ),
        nullable=False,
    )
    content: Mapped[str] = mapped_column(String(MAX_INTERACTION_CONTENT_LENGTH), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    client: Mapped["ClientModel"] = relationship(back_populates="interactions")
    author: Mapped["UserModel"] = relationship(back_populates="interactions")

    @validates("kind")
    def validate_kind(self, _: str, value: InteractionKind | str) -> InteractionKind:
        """Limita los tipos almacenados a los valores admitidos."""
        return InteractionKind(value)

    @validates("content")
    def validate_content(self, _: str, value: str) -> str:
        """Impide guardar notas vacías."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("El contenido de la interacción es obligatorio.")
        return normalized


from app.clients.models import ClientModel  # noqa: E402,F401
from app.users.models import UserModel  # noqa: E402,F401

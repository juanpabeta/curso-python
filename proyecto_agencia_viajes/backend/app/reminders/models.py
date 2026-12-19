"""SQLAlchemy ORM de recordatorios."""

from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ReminderModel(Base):
    """Seguimiento pendiente o completado."""

    __tablename__ = "reminders"
    __table_args__ = (Index("ix_reminders_due_done", "due_date", "done"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False
    )
    inquiry_id: Mapped[int | None] = mapped_column(
        ForeignKey("inquiries.id", ondelete="RESTRICT"), nullable=True
    )
    due_date: Mapped[date] = mapped_column(Date, nullable=False)
    done: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    done_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    client: Mapped["ClientModel"] = relationship(back_populates="reminders")
    inquiry: Mapped["InquiryModel | None"] = relationship(back_populates="reminders")


from app.clients.models import ClientModel  # noqa: E402,F401
from app.inquiries.models import InquiryModel  # noqa: E402,F401

"""Repositorio SQLAlchemy de recordatorios."""
from datetime import date, datetime
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.reminders.models import ReminderModel


class SqlReminderRepository:
    """Persistencia de seguimientos."""
    def __init__(self, db: Session) -> None:
        self.db = db

    def add(self, client_id, inquiry_id, due_date):
        row = ReminderModel(client_id=client_id, inquiry_id=inquiry_id, due_date=due_date, done=False)
        self.db.add(row); self.db.commit(); self.db.refresh(row)
        return row

    def due(self, today: date):
        return list(self.db.scalars(select(ReminderModel).where(ReminderModel.done.is_(False), ReminderModel.due_date <= today).order_by(ReminderModel.due_date)))

    def get(self, reminder_id):
        return self.db.get(ReminderModel, reminder_id)

    def complete(self, reminder_id, done_at: datetime):
        row = self.get(reminder_id)
        row.done, row.done_at = True, done_at
        self.db.commit(); self.db.refresh(row)
        return row

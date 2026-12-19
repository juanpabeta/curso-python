"""Repositorio SQLAlchemy de interacciones."""
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.interactions.models import InteractionModel


class SqlInteractionRepository:
    """Persistencia de interacciones."""
    def __init__(self, db: Session) -> None:
        self.db = db

    def add(self, client_id, author_id, kind, content, created_at):
        row = InteractionModel(client_id=client_id, author_id=author_id, kind=kind, content=content, created_at=created_at)
        self.db.add(row); self.db.commit(); self.db.refresh(row)
        return row

    def list_by_client(self, client_id):
        return list(self.db.scalars(select(InteractionModel).where(InteractionModel.client_id == client_id).order_by(InteractionModel.created_at.desc())))

    def last_contact(self, client_id):
        return self.db.scalar(select(InteractionModel.created_at).where(InteractionModel.client_id == client_id).order_by(InteractionModel.created_at.desc()).limit(1))

"""Repositorio SQLAlchemy de consultas."""
from datetime import datetime
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.inquiries.models import InquiryModel
from app.inquiries.rules import InquiryStage
from app.interactions.models import InteractionModel


class SqlInquiryRepository:
    """Persistencia de consultas y falta de contacto."""
    def __init__(self, db: Session) -> None:
        self.db = db

    def add(self, client_id, destination, tentative_date, created_at):
        row = InquiryModel(client_id=client_id, destination=destination, tentative_date=tentative_date, stage=InquiryStage.NEW, created_at=created_at, updated_at=created_at)
        self.db.add(row); self.db.commit(); self.db.refresh(row)
        return row

    def get(self, inquiry_id):
        return self.db.get(InquiryModel, inquiry_id)

    def update_stage(self, inquiry_id, stage, updated_at):
        row = self.get(inquiry_id)
        row.stage, row.updated_at = stage, updated_at
        self.db.commit(); self.db.refresh(row)
        return row

    def list(self):
        return list(self.db.scalars(select(InquiryModel).order_by(InquiryModel.created_at.desc())))

    def list_without_contact(self, cutoff):
        recent = select(InteractionModel.id).where(InteractionModel.client_id == InquiryModel.client_id, InteractionModel.created_at >= cutoff)
        statement = select(InquiryModel).where(InquiryModel.stage.in_([InquiryStage.NEW, InquiryStage.FOLLOWING_UP]), ~recent.exists()).order_by(InquiryModel.updated_at.desc())
        return list(self.db.scalars(statement))

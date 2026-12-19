"""Consultas agregadas para reportes."""
from datetime import datetime
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.clients.models import ClientModel
from app.inquiries.models import InquiryModel
from app.interactions.models import InteractionModel
from app.inquiries.rules import InquiryStage


class SqlReportReader:
    """Lectura de métricas sin mutar datos."""
    def __init__(self, db: Session) -> None:
        self.db = db

    def monthly(self, year: int):
        month = func.extract("month", InquiryModel.created_at)
        rows = self.db.execute(select(month, func.count()).where(func.extract("year", InquiryModel.created_at) == year).group_by(month)).all()
        return {int(item): count for item, count in rows}

    def conversion(self, date_from: datetime, date_to: datetime):
        rows = self.db.execute(select(InquiryModel.stage, func.count()).where(InquiryModel.updated_at >= date_from, InquiryModel.updated_at < date_to, InquiryModel.stage.in_([InquiryStage.WON, InquiryStage.LOST])).group_by(InquiryModel.stage)).all()
        values = {stage: count for stage, count in rows}
        return values.get(InquiryStage.WON, 0), values.get(InquiryStage.LOST, 0)

    def inactive_clients(self, cutoff: datetime):
        recent = select(InteractionModel.id).where(InteractionModel.client_id == ClientModel.id, InteractionModel.created_at >= cutoff)
        return list(self.db.scalars(select(ClientModel).where(~recent.exists()).order_by(ClientModel.full_name)))

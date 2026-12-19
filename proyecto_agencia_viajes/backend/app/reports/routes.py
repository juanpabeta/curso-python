"""Rutas HTTP de reportes."""
from datetime import date
from fastapi import APIRouter, Depends
from app.auth.dependencies import get_current_user
from app.core.config import settings
from app.core.database import get_db
from app.reports.repository import SqlReportReader
from app.reports.services import conversion_report, inactive_clients_report, monthly_inquiry_report

router = APIRouter(prefix="/reports", tags=["reports"], dependencies=[Depends(get_current_user)])

@router.get("/inquiries-by-month")
def monthly(year: int, db=Depends(get_db)):
    return monthly_inquiry_report(SqlReportReader(db), year)

@router.get("/conversion")
def conversion(date_from: date, date_to: date, db=Depends(get_db)):
    return conversion_report(SqlReportReader(db), date_from, date_to)

@router.get("/inactive-clients")
def inactive(db=Depends(get_db)):
    return inactive_clients_report(SqlReportReader(db), settings.inactive_client_months)

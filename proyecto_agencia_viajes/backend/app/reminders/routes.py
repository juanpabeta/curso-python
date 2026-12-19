"""Rutas HTTP de recordatorios."""
from datetime import date, datetime, timezone
from fastapi import APIRouter, Depends
from app.auth.dependencies import get_current_user
from app.clients.repository import SqlClientRepository
from app.core.database import get_db
from app.inquiries.repository import SqlInquiryRepository
from app.reminders.repository import SqlReminderRepository
from app.reminders.schemas import ReminderCreate, ReminderRead
from app.reminders.services import complete_reminder, list_due_reminders, schedule_reminder

router = APIRouter(prefix="/reminders", tags=["reminders"], dependencies=[Depends(get_current_user)])

@router.post("", response_model=ReminderRead, status_code=201)
def create(request: ReminderCreate, db=Depends(get_db)):
    return schedule_reminder(SqlReminderRepository(db), SqlClientRepository(db), SqlInquiryRepository(db), request.client_id, request.inquiry_id, request.due_date)

@router.get("/due", response_model=list[ReminderRead])
def due(db=Depends(get_db)):
    return list_due_reminders(SqlReminderRepository(db), date.today())

@router.patch("/{reminder_id}/complete", response_model=ReminderRead)
def complete(reminder_id: int, db=Depends(get_db)):
    return complete_reminder(SqlReminderRepository(db), reminder_id, datetime.now(timezone.utc))

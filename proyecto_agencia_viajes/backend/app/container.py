"""Composición de dependencias para los routers."""
from datetime import datetime, timezone
from functools import partial
from fastapi import Depends
from sqlalchemy.orm import Session
from app.auth.services import AuthService
from app.clients.repository import SqlClientRepository
from app.clients.services import add_companion, get_client, register_client, search_clients, update_client
from app.core.config import settings
from app.core.database import get_db
from app.inquiries.repository import SqlInquiryRepository
from app.inquiries.services import advance_inquiry, list_inquiries, open_inquiry
from app.interactions.repository import SqlInteractionRepository
from app.interactions.services import list_interactions, record_interaction
from app.reminders.repository import SqlReminderRepository
from app.reminders.services import complete_reminder, list_due_reminders, schedule_reminder
from app.users.repository import SqlUserRepository


def get_login_service(db: Session = Depends(get_db)):
    """Construye el caso de uso de login."""
    return partial(AuthService(SqlUserRepository(db), settings).login_user)


def get_current_user_service(db: Session = Depends(get_db)):
    """Construye el caso de uso de validación de sesión."""
    return partial(AuthService(SqlUserRepository(db), settings).get_authenticated_user)


def get_register_client_service(db=Depends(get_db)):
    return partial(register_client, SqlClientRepository(db), created_at=datetime.now(timezone.utc))


def get_search_clients_service(db=Depends(get_db)):
    return partial(search_clients, SqlClientRepository(db))


def get_client_service(db=Depends(get_db)):
    return partial(get_client, SqlClientRepository(db))


def get_update_client_service(db=Depends(get_db)):
    return partial(update_client, SqlClientRepository(db))


def get_add_companion_service(db=Depends(get_db)):
    return partial(add_companion, SqlClientRepository(db))


def get_record_interaction_service(db=Depends(get_db)):
    return partial(record_interaction, SqlInteractionRepository(db), SqlClientRepository(db), now=datetime.now(timezone.utc))


def get_list_interactions_service(db=Depends(get_db)):
    return partial(list_interactions, SqlInteractionRepository(db), SqlClientRepository(db))


def get_open_inquiry_service(db=Depends(get_db)):
    return partial(open_inquiry, SqlInquiryRepository(db), SqlClientRepository(db), created_at=datetime.now(timezone.utc))


def get_list_inquiries_service(db=Depends(get_db)):
    return partial(list_inquiries, SqlInquiryRepository(db))


def get_advance_inquiry_service(db=Depends(get_db)):
    return partial(advance_inquiry, SqlInquiryRepository(db), now=datetime.now(timezone.utc))


def get_schedule_reminder_service(db=Depends(get_db)):
    return partial(schedule_reminder, SqlReminderRepository(db), SqlClientRepository(db), SqlInquiryRepository(db))


def get_list_due_reminders_service(db=Depends(get_db)):
    return partial(list_due_reminders, SqlReminderRepository(db))


def get_complete_reminder_service(db=Depends(get_db)):
    return partial(complete_reminder, SqlReminderRepository(db), done_at=datetime.now(timezone.utc))

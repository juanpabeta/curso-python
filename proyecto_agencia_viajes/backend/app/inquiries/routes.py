"""Rutas HTTP de consultas."""
from datetime import datetime, timezone
from fastapi import APIRouter, Depends
from app.auth.dependencies import get_current_user
from app.clients.repository import SqlClientRepository
from app.core.config import settings
from app.core.database import get_db
from app.core.clock import SystemClock
from app.inquiries.repository import SqlInquiryRepository
from app.inquiries.schemas import InquiryCreate, InquiryRead, InquiryStageChange
from app.inquiries.services import advance_inquiry, list_inquiries, list_inquiries_without_contact, open_inquiry

router = APIRouter(prefix="/inquiries", tags=["inquiries"], dependencies=[Depends(get_current_user)])
clock = SystemClock()

@router.post("", response_model=InquiryRead, status_code=201)
def create(request: InquiryCreate, db=Depends(get_db)):
    return open_inquiry(SqlInquiryRepository(db), SqlClientRepository(db), request.client_id, request.destination, request.tentative_date, datetime.now(timezone.utc))

@router.get("", response_model=list[InquiryRead])
def list_all(db=Depends(get_db)):
    return list_inquiries(SqlInquiryRepository(db))

@router.patch("/{inquiry_id}/stage", response_model=InquiryRead)
def stage(inquiry_id: int, request: InquiryStageChange, db=Depends(get_db)):
    return advance_inquiry(SqlInquiryRepository(db), inquiry_id, request.stage, datetime.now(timezone.utc))

@router.get("/without-contact", response_model=list[InquiryRead])
def without_contact(db=Depends(get_db)):
    return list_inquiries_without_contact(SqlInquiryRepository(db), clock, settings.reminder_days_without_contact)

"""Rutas HTTP de interacciones."""
from datetime import datetime, timezone
from fastapi import APIRouter, Depends
from app.auth.dependencies import get_current_user
from app.clients.repository import SqlClientRepository
from app.core.database import get_db
from app.interactions.repository import SqlInteractionRepository
from app.interactions.schemas import InteractionCreate, InteractionRead
from app.interactions.services import list_interactions, record_interaction

router = APIRouter(prefix="/clients/{client_id}/interactions", tags=["interactions"], dependencies=[Depends(get_current_user)])

@router.post("", response_model=InteractionRead, status_code=201)
def create(client_id: int, request: InteractionCreate, user=Depends(get_current_user), db=Depends(get_db)):
    return record_interaction(SqlInteractionRepository(db), SqlClientRepository(db), client_id, user.id, request.kind, request.content, datetime.now(timezone.utc))

@router.get("", response_model=list[InteractionRead])
def list_all(client_id: int, db=Depends(get_db)):
    return list_interactions(SqlInteractionRepository(db), SqlClientRepository(db), client_id)

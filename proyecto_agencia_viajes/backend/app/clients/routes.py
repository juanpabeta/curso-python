"""Rutas HTTP de clientes."""
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, status
from app.auth.dependencies import get_current_user
from app.clients.repository import SqlClientRepository
from app.clients.schemas import ClientCreate, ClientRead, ClientUpdate, CompanionCreate, CompanionRead
from app.clients.services import add_companion, get_client, list_companions, register_client, search_clients, update_client
from app.core.database import get_db

router = APIRouter(prefix="/clients", tags=["clients"], dependencies=[Depends(get_current_user)])

@router.post("", response_model=ClientRead, status_code=status.HTTP_201_CREATED)
def create(request: ClientCreate, db=Depends(get_db)):
    return register_client(SqlClientRepository(db), request.full_name, request.phone, str(request.email) if request.email else None, datetime.now(timezone.utc))

@router.get("", response_model=list[ClientRead])
def list_all(q: str | None = None, db=Depends(get_db)):
    return search_clients(SqlClientRepository(db), q)

@router.get("/{client_id}", response_model=ClientRead)
def get(client_id: int, db=Depends(get_db)):
    return get_client(SqlClientRepository(db), client_id)

@router.patch("/{client_id}", response_model=ClientRead)
def update(client_id: int, request: ClientUpdate, db=Depends(get_db)):
    return update_client(SqlClientRepository(db), client_id, request.model_dump(exclude_unset=True))

@router.post("/{client_id}/companions", response_model=CompanionRead, status_code=201)
def create_companion(client_id: int, request: CompanionCreate, db=Depends(get_db)):
    return add_companion(SqlClientRepository(db), client_id, request.full_name, request.relationship)

@router.get("/{client_id}/companions", response_model=list[CompanionRead])
def companions(client_id: int, db=Depends(get_db)):
    return list_companions(SqlClientRepository(db), client_id)

"""Repositorio SQLAlchemy de clientes."""
from sqlalchemy import or_, select
from sqlalchemy.orm import Session
from app.clients.models import ClientModel, CompanionModel


class SqlClientRepository:
    """Persistencia de clientes y acompañantes."""
    def __init__(self, db: Session) -> None:
        self.db = db

    def add(self, full_name, phone, email, created_at):
        row = ClientModel(full_name=full_name, phone=phone, email=email, created_at=created_at)
        self.db.add(row); self.db.commit(); self.db.refresh(row)
        return row

    def get(self, client_id):
        return self.db.get(ClientModel, client_id)

    def list(self, query=None):
        statement = select(ClientModel).order_by(ClientModel.full_name)
        if query:
            pattern = f"%{query}%"
            statement = statement.where(or_(ClientModel.full_name.ilike(pattern), ClientModel.phone.ilike(pattern)))
        return list(self.db.scalars(statement))

    def update(self, client_id, changes):
        row = self.get(client_id)
        if row is None:
            return None
        for key, value in changes.items():
            if value is not None:
                setattr(row, key, value)
        self.db.commit(); self.db.refresh(row)
        return row

    def add_companion(self, client_id, full_name, relationship):
        row = CompanionModel(client_id=client_id, full_name=full_name, relationship_label=relationship)
        self.db.add(row); self.db.commit(); self.db.refresh(row)
        return row

    def list_companions(self, client_id):
        return list(self.db.scalars(select(CompanionModel).where(CompanionModel.client_id == client_id).order_by(CompanionModel.full_name)))


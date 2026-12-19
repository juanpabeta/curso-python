from sqlalchemy.orm import Session

from app.users.models import UserModel


class SqlUserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_username(self, username: str) -> UserModel | None:
        row = self.db.query(UserModel).filter_by(username=username).first()
        return row

    def get(self, user_id: int) -> UserModel | None:
        row = self.db.get(UserModel, user_id)
        return row

    def get_by_id(self, user_id: int) -> UserModel | None:
        """Alias used by authentication."""
        return self.get(user_id)

    def add(self, username: str, password_hash: str, full_name: str = "") -> UserModel:
        row = UserModel(username=username, password_hash=password_hash, full_name=full_name, is_active=True)
        self.db.add(row)
        self.db.commit()
        self.db.refresh(row)
        return row
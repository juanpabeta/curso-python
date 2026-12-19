"""Crea un usuario de Itinera desde la línea de comandos."""
import argparse
from app.core.config import settings
from app.core.database import SessionFactory
from app.users.repository import SqlUserRepository
from app.users.services import create_user

parser = argparse.ArgumentParser()
parser.add_argument("username")
parser.add_argument("password")
parser.add_argument("full_name", nargs="?", default="")
args = parser.parse_args()
with SessionFactory() as db:
    create_user(SqlUserRepository(db), args.username, args.password, settings, args.full_name)
print(f"Usuario creado: {args.username}")

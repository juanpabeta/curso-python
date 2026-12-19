"""Punto de composición de la API Itinera."""
from contextlib import asynccontextmanager
from pathlib import Path
from alembic import command
from alembic.config import Config
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth.routes import router as auth_router
from app.clients.routes import router as clients_router
from app.core.config import settings
from app.core.database import SessionFactory, register_models
from app.core.error_handlers import register_error_handlers
from app.inquiries.routes import router as inquiries_router
from app.interactions.routes import router as interactions_router
from app.reminders.routes import router as reminders_router
from app.reports.routes import router as reports_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Configura sesiones y aplica las migraciones antes de servir tráfico."""
    register_models()
    app.state.session_factory = SessionFactory
    alembic_config = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    command.upgrade(alembic_config, "head")
    yield


app = FastAPI(title="Itinera API", version="2.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=[settings.cors_origin], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(auth_router, prefix="/api")
app.include_router(clients_router, prefix="/api")
app.include_router(interactions_router, prefix="/api")
app.include_router(inquiries_router, prefix="/api")
app.include_router(reminders_router, prefix="/api")
app.include_router(reports_router, prefix="/api")
register_error_handlers(app)


@app.get("/health")
def health() -> dict[str, str]:
    """Endpoint técnico público."""
    return {"status": "ok"}

"""Configuración de aplicación validada desde el entorno y el archivo .env."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field, SecretStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Configuración tipada de Itinera."""

    model_config = SettingsConfigDict(
        env_file=BACKEND_ROOT / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "Itinera"
    app_env: str = Field(default="development", alias="APP_ENV")
    jwt_secret: SecretStr = Field(
        default="development-secret-change-me-32-characters",
        alias="JWT_SECRET",
    )
    jwt_expiration: int = Field(default=60, gt=0, alias="JWT_EXPIRATION")
    database_url: str = Field(
        default="postgresql+psycopg://itinera:itinera@localhost:5432/itinera",
        alias="DATABASE_URL",
    )
    reminder_days_without_contact: int = Field(
        default=3, ge=1, alias="REMINDER_DAYS_WITHOUT_CONTACT"
    )
    inactive_client_months: int = Field(default=12, ge=1, alias="INACTIVE_CLIENT_MONTHS")
    cookie_secure: bool = Field(default=False, alias="COOKIE_SECURE")
    cors_origin: str = Field(default="http://localhost:5173", alias="CORS_ORIGIN")
    bcrypt_rounds: int = Field(default=12, ge=10, le=16, alias="BCRYPT_ROUNDS")

    @field_validator("jwt_secret")
    @classmethod
    def validate_jwt_secret(cls, value: SecretStr) -> SecretStr:
        """Exige una clave JWT aleatoria con longitud suficiente."""
        if len(value.get_secret_value()) < 32:
            raise ValueError("JWT_SECRET debe tener al menos 32 caracteres")
        return value

    @field_validator("cors_origin")
    @classmethod
    def validate_cors_origin(cls, value: str) -> str:
        """Acepta un solo origen HTTP(S) sin rutas."""
        normalized = value.rstrip("/")
        if not normalized.startswith(("http://", "https://")) or "/" in normalized.split("://", 1)[1]:
            raise ValueError("CORS_ORIGIN debe ser un origen HTTP o HTTPS")
        return normalized

    @model_validator(mode="after")
    def require_secure_cookie_in_production(self) -> "Settings":
        """Impide iniciar producción si la cookie no usa Secure."""
        if self.app_env.lower() == "production" and not self.cookie_secure:
            raise ValueError("COOKIE_SECURE debe ser true en producción")
        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Devuelve la configuración cargada una vez por proceso."""
    return Settings()


settings = get_settings()

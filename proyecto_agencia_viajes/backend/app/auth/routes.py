"""Rutas públicas y de sesión."""
from fastapi import APIRouter, Depends, Response
from app.auth.dependencies import get_current_user
from app.auth.schemas import LoginRequest
from app.auth.services import AuthService
from app.container import get_login_service
from app.core.config import settings

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login")
def login(request: LoginRequest, response: Response, service=Depends(get_login_service)):
    result = service(request.username, request.password)
    response.set_cookie("access_token", result.access_token, httponly=True, samesite="lax", secure=settings.cookie_secure, max_age=settings.jwt_expiration * 60)
    return {"message": "Inicio de sesión correcto"}

@router.post("/logout")
def logout(response: Response, _: object = Depends(get_current_user)):
    response.delete_cookie("access_token")
    return {"message": "Sesión cerrada"}


@router.get("/me")
def me(user=Depends(get_current_user)):
    """Devuelve la cuenta autenticada sin datos sensibles."""
    return {"id": user.id, "username": user.username, "is_active": user.is_active}

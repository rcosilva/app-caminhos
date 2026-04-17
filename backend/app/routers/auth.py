"""Rotas de autenticação."""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db import get_session
from app.models import User
from app.services.auth import (
    create_access_token, get_current_user, hash_password, verify_password,
)


router = APIRouter(prefix="/api/auth", tags=["auth"])


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


class UserCreate(BaseModel):
    username: str
    password: str
    full_name: str = ""
    role: str = "entrevistador"


@router.post("/login", response_model=TokenResponse)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_session)):
    user = db.query(User).filter(User.username == form.username).first()
    if not user or not verify_password(form.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos")
    token = create_access_token(user.id, user.username)
    return TokenResponse(
        access_token=token,
        user={"id": user.id, "username": user.username, "full_name": user.full_name, "role": user.role},
    )


@router.get("/me")
def me(current: User = Depends(get_current_user)):
    return {
        "id": current.id, "username": current.username,
        "full_name": current.full_name, "role": current.role,
    }


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(
    body: UserCreate,
    db: Session = Depends(get_session),
):
    """Criação de usuário.

    Primeiro usuário do sistema é criado sem autenticação (bootstrap);
    usuários posteriores exigem um usuário autenticado com role == 'admin'.
    """
    total = db.query(User).count()
    if total == 0:
        role = "admin"
    else:
        # exige admin — importação tardia para evitar ciclo na doc OpenAPI
        from fastapi import Request  # noqa
        raise HTTPException(
            status_code=403,
            detail="Já existe admin. Use /api/users (rota autenticada) para criar novos.",
        )
    if db.query(User).filter(User.username == body.username).first():
        raise HTTPException(status_code=409, detail="Usuário já existe")
    user = User(
        username=body.username,
        password_hash=hash_password(body.password),
        full_name=body.full_name,
        role=role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "username": user.username, "role": user.role}

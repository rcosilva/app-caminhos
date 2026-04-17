"""Configurações do app (API key Anthropic, modelo padrão, DPI do render)."""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db import get_session
from app.models import AppSetting, User
from app.services.auth import get_current_user_optional


router = APIRouter(prefix="/api/settings", tags=["settings"])


DEFAULT_SETTINGS = {
    "anthropic_api_key": "",
    "vision_model": "claude-sonnet-4-5",
    "render_dpi": "200",
}


class SettingsOut(BaseModel):
    vision_model: str
    render_dpi: str
    anthropic_api_key_set: bool


class SettingsIn(BaseModel):
    anthropic_api_key: str | None = None
    vision_model: str | None = None
    render_dpi: str | None = None


def _get_all(db: Session) -> dict[str, str]:
    rows = db.query(AppSetting).all()
    values = {k: v for k, v in DEFAULT_SETTINGS.items()}
    for r in rows:
        values[r.key] = r.value
    return values


@router.get("", response_model=SettingsOut)
def get_settings(db: Session = Depends(get_session)):
    s = _get_all(db)
    return SettingsOut(
        vision_model=s["vision_model"],
        render_dpi=s["render_dpi"],
        anthropic_api_key_set=bool(s["anthropic_api_key"]),
    )


def _upsert(db: Session, key: str, value: str) -> None:
    row = db.get(AppSetting, key)
    if row is None:
        db.add(AppSetting(key=key, value=value))
    else:
        row.value = value


@router.put("", response_model=SettingsOut)
def update_settings(
    body: SettingsIn,
    db: Session = Depends(get_session),
    current: User | None = Depends(get_current_user_optional),
):
    # Rede local: permite update sem auth enquanto não houver users; com users
    # cadastrados, exige admin.
    from app.models import User as UserModel
    if db.query(UserModel).count() > 0 and (current is None or current.role != "admin"):
        raise HTTPException(status_code=403, detail="Apenas admin pode alterar configurações")

    if body.anthropic_api_key is not None:
        _upsert(db, "anthropic_api_key", body.anthropic_api_key.strip())
    if body.vision_model is not None:
        _upsert(db, "vision_model", body.vision_model.strip())
    if body.render_dpi is not None:
        try:
            int(body.render_dpi)
        except ValueError:
            raise HTTPException(status_code=400, detail="render_dpi deve ser numérico")
        _upsert(db, "render_dpi", body.render_dpi.strip())
    db.commit()
    return get_settings(db)


@router.post("/test-anthropic")
def test_anthropic(db: Session = Depends(get_session)):
    """Faz uma chamada mínima ao endpoint /v1/messages para validar a chave."""
    s = _get_all(db)
    api_key = s["anthropic_api_key"]
    if not api_key:
        raise HTTPException(status_code=400, detail="API key não configurada")
    try:
        from anthropic import Anthropic
        client = Anthropic(api_key=api_key)
        resp = client.messages.create(
            model=s["vision_model"],
            max_tokens=16,
            messages=[{"role": "user", "content": "ping"}],
        )
        return {"ok": True, "model": resp.model, "stop_reason": resp.stop_reason}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Falha: {e}")

"""CRUD de submissions. Criação consome número global único."""
from __future__ import annotations

import json
from datetime import datetime, date
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.db import get_session
from app.forms import FORMS, get_form
from app.models import Submission, User, TIPOS_VALIDOS
from app.services.auth import get_current_user, get_current_user_optional
from app.services.numbering import next_numero, peek_numero
from app.services.validation import ValidationError, validate_payload


router = APIRouter(prefix="/api/submissions", tags=["submissions"])


class SubmissionIn(BaseModel):
    tipo_instrumento: str = Field(..., description="'01', '02', '03' ou '04'")
    payload: dict[str, Any]
    status: str = Field(default="submitted", description="'draft' ou 'submitted'")
    scan_pdf_path: str | None = None
    scan_job_id: int | None = None


class SubmissionOut(BaseModel):
    id: int
    numero: int
    tipo_instrumento: str
    status: str
    data_entrevista: date | None
    entrevistador: str | None
    supervisor: str | None
    facilitador: str | None
    payload: dict[str, Any]
    scan_pdf_path: str | None
    created_by: int | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


def _to_out(sub: Submission) -> SubmissionOut:
    return SubmissionOut(
        id=sub.id,
        numero=sub.numero,
        tipo_instrumento=sub.tipo_instrumento,
        status=sub.status,
        data_entrevista=sub.data_entrevista,
        entrevistador=sub.entrevistador,
        supervisor=sub.supervisor,
        facilitador=sub.facilitador,
        payload=json.loads(sub.payload_json),
        scan_pdf_path=sub.scan_pdf_path,
        created_by=sub.created_by,
        created_at=sub.created_at,
        updated_at=sub.updated_at,
    )


@router.get("/preview-numero")
def preview_numero(db: Session = Depends(get_session)):
    return {"proximo_numero": peek_numero(db)}


@router.get("", response_model=list[SubmissionOut])
def list_submissions(
    tipo: str | None = Query(None),
    status: str | None = Query(None),
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_session),
):
    q = db.query(Submission).order_by(Submission.numero.desc())
    if tipo:
        q = q.filter(Submission.tipo_instrumento == tipo)
    if status:
        q = q.filter(Submission.status == status)
    return [_to_out(s) for s in q.offset(offset).limit(limit).all()]


@router.get("/{sub_id}", response_model=SubmissionOut)
def get_submission(sub_id: int, db: Session = Depends(get_session)):
    sub = db.get(Submission, sub_id)
    if sub is None:
        raise HTTPException(status_code=404, detail="Submission não encontrada")
    return _to_out(sub)


@router.post("", response_model=SubmissionOut, status_code=201)
def create_submission(
    body: SubmissionIn,
    db: Session = Depends(get_session),
    current: User | None = Depends(get_current_user_optional),
):
    if body.tipo_instrumento not in TIPOS_VALIDOS:
        raise HTTPException(status_code=400, detail="tipo_instrumento inválido")
    if body.tipo_instrumento not in FORMS:
        raise HTTPException(
            status_code=400,
            detail=f"Instrumento {body.tipo_instrumento} ainda não implementado",
        )
    form = get_form(body.tipo_instrumento)
    try:
        normalized = validate_payload(form, body.payload)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail={"erros": e.errors})

    numero = next_numero(db)

    # Metadados comuns são copiados para colunas dedicadas (para indexar/filtrar),
    # mas permanecem também no payload JSON para consistência do CSV.
    data_raw = normalized.get("data_entrevista")
    data_val: date | None = None
    if data_raw:
        try:
            data_val = date.fromisoformat(data_raw)
        except ValueError:
            data_val = None
    entrevistador = normalized.get("entrevistador")
    supervisor = normalized.get("supervisor")
    facilitador = normalized.get("facilitador")

    sub = Submission(
        numero=numero,
        tipo_instrumento=body.tipo_instrumento,
        status=body.status,
        data_entrevista=data_val,
        entrevistador=entrevistador,
        supervisor=supervisor,
        facilitador=facilitador,
        payload_json=json.dumps(normalized, ensure_ascii=False),
        scan_pdf_path=body.scan_pdf_path,
        scan_job_id=body.scan_job_id,
        created_by=current.id if current else None,
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return _to_out(sub)


@router.put("/{sub_id}", response_model=SubmissionOut)
def update_submission(
    sub_id: int,
    body: SubmissionIn,
    db: Session = Depends(get_session),
    current: User | None = Depends(get_current_user_optional),
):
    sub = db.get(Submission, sub_id)
    if sub is None:
        raise HTTPException(status_code=404, detail="Submission não encontrada")
    if body.tipo_instrumento != sub.tipo_instrumento:
        raise HTTPException(status_code=400, detail="Tipo de instrumento não pode ser alterado")
    form = get_form(sub.tipo_instrumento)
    try:
        normalized = validate_payload(form, body.payload)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail={"erros": e.errors})

    data_raw = normalized.get("data_entrevista")
    if data_raw:
        try:
            sub.data_entrevista = date.fromisoformat(data_raw)
        except ValueError:
            pass
    sub.entrevistador = normalized.get("entrevistador", sub.entrevistador)
    sub.supervisor = normalized.get("supervisor", sub.supervisor)
    sub.facilitador = normalized.get("facilitador", sub.facilitador)
    sub.payload_json = json.dumps(normalized, ensure_ascii=False)
    sub.status = body.status
    db.commit()
    db.refresh(sub)
    return _to_out(sub)

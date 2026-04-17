"""Métricas agregadas para o dashboard.

Consultas usam `json_extract(payload_json, '$.qNN')` (SQLite JSON1).
Como nem todos os instrumentos estão implementados ainda, as métricas
que dependem de questões específicas só aparecem se houver dados.
"""
from __future__ import annotations

from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import func, text
from sqlalchemy.orm import Session

from app.db import get_session
from app.models import Submission


router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/stats")
def stats(db: Session = Depends(get_session)):
    total = db.query(func.count(Submission.id)).scalar() or 0

    por_instrumento_raw = (
        db.query(Submission.tipo_instrumento, func.count(Submission.id))
        .group_by(Submission.tipo_instrumento)
        .all()
    )
    por_instrumento = {tipo: int(n) for tipo, n in por_instrumento_raw}

    por_dia_raw = (
        db.query(func.date(Submission.created_at), func.count(Submission.id))
        .filter(Submission.created_at >= datetime.utcnow() - timedelta(days=30))
        .group_by(func.date(Submission.created_at))
        .order_by(func.date(Submission.created_at))
        .all()
    )
    por_dia = [{"dia": d, "total": int(n)} for d, n in por_dia_raw]

    cor_raca_raw = db.execute(
        text(
            "SELECT json_extract(payload_json, '$.cor_raca') AS v, COUNT(*) "
            "FROM submissions GROUP BY v"
        )
    ).all()
    cor_raca = {str(v) if v is not None else "null": int(n) for v, n in cor_raca_raw}

    genero_raw = db.execute(
        text(
            "SELECT json_extract(payload_json, '$.genero') AS v, COUNT(*) "
            "FROM submissions GROUP BY v"
        )
    ).all()
    genero = {str(v) if v is not None else "null": int(n) for v, n in genero_raw}

    faixa_etaria_raw = db.execute(
        text(
            """
            SELECT CASE
                WHEN CAST(json_extract(payload_json, '$.idade') AS INTEGER) < 18 THEN 'menor_18'
                WHEN CAST(json_extract(payload_json, '$.idade') AS INTEGER) BETWEEN 18 AND 29 THEN '18_29'
                WHEN CAST(json_extract(payload_json, '$.idade') AS INTEGER) BETWEEN 30 AND 44 THEN '30_44'
                WHEN CAST(json_extract(payload_json, '$.idade') AS INTEGER) BETWEEN 45 AND 59 THEN '45_59'
                WHEN CAST(json_extract(payload_json, '$.idade') AS INTEGER) >= 60 THEN '60_mais'
                ELSE 'desconhecida'
            END AS faixa,
            COUNT(*)
            FROM submissions
            GROUP BY faixa
            """
        )
    ).all()
    faixa_etaria = {f: int(n) for f, n in faixa_etaria_raw}

    return {
        "total": int(total),
        "por_instrumento": por_instrumento,
        "por_dia": por_dia,
        "cor_raca": cor_raca,
        "genero": genero,
        "faixa_etaria": faixa_etaria,
    }

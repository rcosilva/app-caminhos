"""Export CSV por tipo de instrumento."""
import json

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.db import get_session
from app.forms import get_form
from app.models import Submission
from app.services.csv_export import submissions_to_csv


router = APIRouter(prefix="/api/export", tags=["export"])


@router.get("/{tipo}.csv")
def export_csv(
    tipo: str,
    status: str | None = Query(None),
    db: Session = Depends(get_session),
):
    try:
        form = get_form(tipo)
    except KeyError:
        raise HTTPException(status_code=404, detail="Tipo desconhecido")

    q = db.query(Submission).filter(Submission.tipo_instrumento == tipo).order_by(Submission.numero.asc())
    if status:
        q = q.filter(Submission.status == status)
    subs = q.all()

    def _rows():
        for s in subs:
            meta = {
                "numero": s.numero,
                "data_entrevista": s.data_entrevista.isoformat() if s.data_entrevista else "",
                "entrevistador": s.entrevistador or "",
                "supervisor": s.supervisor or "",
                "facilitador": s.facilitador or "",
                "status": s.status,
                "created_at": s.created_at.isoformat(timespec="seconds"),
            }
            yield meta, json.loads(s.payload_json)

    csv_text = submissions_to_csv(form, _rows())
    # BOM para o Excel reconhecer UTF-8
    content = "\ufeff" + csv_text
    filename = f"caminhos_{tipo}.csv"
    return Response(
        content=content,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )

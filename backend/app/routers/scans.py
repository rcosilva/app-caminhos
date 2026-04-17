"""Upload em lote de scans + pipeline de pré-preenchimento via Vision."""
from __future__ import annotations

import json
import shutil
import uuid
from pathlib import Path

from fastapi import APIRouter, BackgroundTasks, Depends, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.config import SCANS_DIR
from app.db import SessionLocal, get_session
from app.forms import get_form
from app.models import AppSetting, ScanItem, ScanJob, TIPOS_VALIDOS, User
from app.services.auth import get_current_user_optional
from app.services.vision import prefill_from_scan


router = APIRouter(prefix="/api/scans", tags=["scans"])


def _get_settings(db: Session) -> dict[str, str]:
    rows = db.query(AppSetting).all()
    return {r.key: r.value for r in rows}


def _process_item(item_id: int) -> None:
    """Executado em background task. Abre sua própria sessão."""
    db = SessionLocal()
    try:
        item = db.get(ScanItem, item_id)
        if item is None:
            return
        item.status = "processing"
        db.commit()
        try:
            job = db.get(ScanJob, item.job_id)
            form = get_form(job.tipo_instrumento)
            settings = _get_settings(db)
            api_key = settings.get("anthropic_api_key", "")
            model = settings.get("vision_model", "claude-sonnet-4-5")
            try:
                dpi = int(settings.get("render_dpi", "200"))
            except ValueError:
                dpi = 200
            prefill = prefill_from_scan(form, item.pdf_path, api_key, model=model, dpi=dpi)
            item.vision_prefill_json = json.dumps(prefill, ensure_ascii=False)
            item.status = "ready_for_review"
        except Exception as e:  # noqa: BLE001
            item.status = "error"
            item.error_message = str(e)
        finally:
            job = db.get(ScanJob, item.job_id)
            if job is not None:
                job.processed = (job.processed or 0) + 1
            db.commit()
    finally:
        db.close()


@router.post("/jobs", status_code=201)
def create_job(
    background: BackgroundTasks,
    tipo_instrumento: str = Form(...),
    files: list[UploadFile] = File(...),
    db: Session = Depends(get_session),
    current: User | None = Depends(get_current_user_optional),
):
    if tipo_instrumento not in TIPOS_VALIDOS:
        raise HTTPException(status_code=400, detail="tipo_instrumento inválido")
    if not files:
        raise HTTPException(status_code=400, detail="Envie ao menos 1 arquivo")

    job = ScanJob(
        tipo_instrumento=tipo_instrumento,
        uploaded_by=current.id if current else None,
        total_files=len(files),
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    job_dir = Path(SCANS_DIR) / str(job.id)
    job_dir.mkdir(parents=True, exist_ok=True)

    item_ids: list[int] = []
    for upload in files:
        safe_name = Path(upload.filename or f"scan-{uuid.uuid4().hex}.pdf").name
        # Evita colisão se vierem 2 arquivos com o mesmo nome
        dst = job_dir / safe_name
        if dst.exists():
            dst = job_dir / f"{uuid.uuid4().hex}-{safe_name}"
        with open(dst, "wb") as out:
            shutil.copyfileobj(upload.file, out)
        item = ScanItem(
            job_id=job.id,
            filename=safe_name,
            pdf_path=str(dst),
            status="queued",
        )
        db.add(item)
        db.commit()
        db.refresh(item)
        item_ids.append(item.id)

    for iid in item_ids:
        background.add_task(_process_item, iid)

    return {"job_id": job.id, "total": len(files), "items": item_ids}


@router.get("/jobs")
def list_jobs(db: Session = Depends(get_session)):
    jobs = db.query(ScanJob).order_by(ScanJob.id.desc()).all()
    return [
        {
            "id": j.id,
            "tipo_instrumento": j.tipo_instrumento,
            "total_files": j.total_files,
            "processed": j.processed,
            "created_at": j.created_at.isoformat(timespec="seconds"),
        }
        for j in jobs
    ]


@router.get("/jobs/{job_id}")
def get_job(job_id: int, db: Session = Depends(get_session)):
    job = db.get(ScanJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job não encontrado")
    items = [
        {
            "id": it.id,
            "filename": it.filename,
            "status": it.status,
            "submission_id": it.submission_id,
            "error_message": it.error_message,
            "has_prefill": bool(it.vision_prefill_json),
        }
        for it in job.items
    ]
    return {
        "id": job.id,
        "tipo_instrumento": job.tipo_instrumento,
        "total_files": job.total_files,
        "processed": job.processed,
        "items": items,
    }


@router.get("/items/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_session)):
    item = db.get(ScanItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return {
        "id": item.id,
        "job_id": item.job_id,
        "filename": item.filename,
        "status": item.status,
        "prefill": json.loads(item.vision_prefill_json) if item.vision_prefill_json else None,
        "submission_id": item.submission_id,
        "error_message": item.error_message,
    }


@router.get("/items/{item_id}/pdf")
def get_item_pdf(item_id: int, db: Session = Depends(get_session)):
    item = db.get(ScanItem, item_id)
    if item is None or not Path(item.pdf_path).exists():
        raise HTTPException(status_code=404, detail="PDF não encontrado")
    return FileResponse(item.pdf_path, media_type="application/pdf", filename=item.filename)


@router.post("/items/{item_id}/reprocess")
def reprocess_item(
    item_id: int,
    background: BackgroundTasks,
    db: Session = Depends(get_session),
):
    item = db.get(ScanItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    item.status = "queued"
    item.error_message = None
    db.commit()
    background.add_task(_process_item, item.id)
    return {"ok": True}

"""Modelos SQLAlchemy."""
from datetime import datetime
from sqlalchemy import (
    Integer, String, DateTime, ForeignKey, Text, Date, UniqueConstraint, Index
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base

# Códigos de tipo de instrumento
TIPO_FICHA_ADULTOS = "01"
TIPO_FICHA_CRIANCAS = "02"
TIPO_QUEST_ADULTOS = "03"
TIPO_QUEST_ADOLESCENTES = "04"
TIPOS_VALIDOS = {TIPO_FICHA_ADULTOS, TIPO_FICHA_CRIANCAS, TIPO_QUEST_ADULTOS, TIPO_QUEST_ADOLESCENTES}


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    role: Mapped[str] = mapped_column(String(32), nullable=False, default="entrevistador")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)


class SequenceCounter(Base):
    """Contador global atômico (uma linha com id=1)."""
    __tablename__ = "sequence_counter"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    next_value: Mapped[int] = mapped_column(Integer, nullable=False, default=1)


class Submission(Base):
    __tablename__ = "submissions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    numero: Mapped[int] = mapped_column(Integer, unique=True, nullable=False)
    tipo_instrumento: Mapped[str] = mapped_column(String(2), nullable=False)
    status: Mapped[str] = mapped_column(String(16), nullable=False, default="submitted")
    data_entrevista: Mapped[Date | None] = mapped_column(Date, nullable=True)
    entrevistador: Mapped[str | None] = mapped_column(String(255), nullable=True)
    supervisor: Mapped[str | None] = mapped_column(String(255), nullable=True)
    facilitador: Mapped[str | None] = mapped_column(String(255), nullable=True)
    payload_json: Mapped[str] = mapped_column(Text, nullable=False)
    scan_pdf_path: Mapped[str | None] = mapped_column(String(512), nullable=True)
    scan_job_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("scan_jobs.id"), nullable=True)
    created_by: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    __table_args__ = (
        Index("idx_submissions_tipo", "tipo_instrumento"),
        Index("idx_submissions_status", "status"),
        Index("idx_submissions_created_at", "created_at"),
    )


class ScanJob(Base):
    __tablename__ = "scan_jobs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tipo_instrumento: Mapped[str] = mapped_column(String(2), nullable=False)
    uploaded_by: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)
    total_files: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    processed: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    items: Mapped[list["ScanItem"]] = relationship(back_populates="job", cascade="all, delete-orphan")


class ScanItem(Base):
    __tablename__ = "scan_items"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    job_id: Mapped[int] = mapped_column(Integer, ForeignKey("scan_jobs.id"), nullable=False)
    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    pdf_path: Mapped[str] = mapped_column(String(512), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="queued")
    vision_prefill_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    submission_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("submissions.id"), nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    job: Mapped[ScanJob] = relationship(back_populates="items")


class AppSetting(Base):
    __tablename__ = "app_settings"
    key: Mapped[str] = mapped_column(String(64), primary_key=True)
    value: Mapped[str] = mapped_column(Text, nullable=False, default="")

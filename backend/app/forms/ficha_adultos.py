"""Instrumento 01 — Ficha Cadastral dos Adultos (1 página)."""
from app.forms._comum import ficha_adultos_sections
from app.forms.schema_types import Form


FORM_FICHA_ADULTOS = Form(
    tipo="01",
    codigo_instrumento=1,
    titulo="Ficha Cadastral dos Adultos",
    secoes=ficha_adultos_sections(),
)

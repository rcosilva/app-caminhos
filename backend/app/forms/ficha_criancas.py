"""Instrumento 02 — Ficha Cadastral das Crianças (2 páginas).

Igual à Ficha dos Adultos + seções V (Domicílio, marcar até 3), VI (Escola, single)
e VII (Moradores, multi).
"""
from app.forms._comum import ficha_criancas_sections
from app.forms.schema_types import Form


FORM_FICHA_CRIANCAS = Form(
    tipo="02",
    codigo_instrumento=2,
    titulo="Ficha Cadastral das Crianças",
    secoes=ficha_criancas_sections(),
)

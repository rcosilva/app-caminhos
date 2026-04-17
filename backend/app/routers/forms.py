"""Entrega o schema declarativo dos formulários para o frontend."""
from fastapi import APIRouter, HTTPException

from app.forms import FORMS, get_form


router = APIRouter(prefix="/api/forms", tags=["forms"])


@router.get("")
def list_forms():
    return [
        {"tipo": f.tipo, "codigo_instrumento": f.codigo_instrumento, "titulo": f.titulo}
        for f in FORMS.values()
    ]


@router.get("/{tipo}/schema")
def form_schema(tipo: str):
    try:
        form = get_form(tipo)
    except KeyError:
        raise HTTPException(status_code=404, detail="Tipo de instrumento desconhecido")
    return form.to_dict()

"""Metadados declarativos dos 4 instrumentos. Fonte única de verdade."""
from app.forms.schema_types import Form, Section, Question, Option, GridRow, GridColumn
from app.forms.ficha_adultos import FORM_FICHA_ADULTOS
from app.forms.ficha_criancas import FORM_FICHA_CRIANCAS
from app.forms.quest_adultos import FORM_QUEST_ADULTOS
from app.forms.quest_adolescentes import FORM_QUEST_ADOLESCENTES

FORMS: dict[str, Form] = {
    "01": FORM_FICHA_ADULTOS,
    "02": FORM_FICHA_CRIANCAS,
    "03": FORM_QUEST_ADULTOS,
    "04": FORM_QUEST_ADOLESCENTES,
}


def get_form(tipo: str) -> Form:
    if tipo not in FORMS:
        raise KeyError(f"Tipo de instrumento desconhecido: {tipo}")
    return FORMS[tipo]


__all__ = ["Form", "Section", "Question", "Option", "GridRow", "GridColumn", "FORMS", "get_form"]

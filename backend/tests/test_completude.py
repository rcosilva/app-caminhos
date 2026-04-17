"""Verifica que os 4 instrumentos estão carregados e com quantidade
mínima esperada de questões por seção. Protege contra regressões onde
alguma questão desapareça do metadado."""
from __future__ import annotations

from app.forms import FORMS


def _secoes_map(tipo: str) -> dict[str, int]:
    form = FORMS[tipo]
    return {s.id: len(s.questoes) for s in form.secoes}


def test_todos_instrumentos_registrados():
    assert set(FORMS.keys()) == {"01", "02", "03", "04"}


def test_ficha_adultos_completude():
    sec = _secoes_map("01")
    # cabeçalho: 8 campos, I: 4, II: 5, III: 1, IV: 1
    assert sec["cabecalho"] == 8
    assert sec["I"] == 4
    assert sec["II"] == 5
    assert sec["III"] == 1
    assert sec["IV"] == 1


def test_ficha_criancas_completude():
    sec = _secoes_map("02")
    # Inclui tudo de adultos + V/VI/VII (uma questão cada, múltipla escolha)
    for k in ("cabecalho", "I", "II", "III", "IV", "V", "VI", "VII"):
        assert k in sec, f"seção {k} ausente"
    assert sec["V"] >= 1
    assert sec["VI"] >= 1
    assert sec["VII"] >= 1


def test_quest_adultos_completude():
    sec = _secoes_map("03")
    # ficha adultos + seção "questionario"
    assert "questionario" in sec
    # 73 questões nominais, com q53 expandida em 6 pares → ~78 questões Question()
    assert sec["questionario"] >= 73


def test_quest_adolescentes_completude():
    sec = _secoes_map("04")
    # ficha crianças + seção "questionario"
    for k in ("cabecalho", "I", "II", "III", "IV", "V", "VI", "VII", "questionario"):
        assert k in sec, f"seção {k} ausente"
    # 58 questões nominais (com q14/q34/q44+ expandidas, fica acima)
    assert sec["questionario"] >= 58


def test_quest_adultos_tem_skip_logic():
    form = FORMS["03"]
    qs = {q.id: q for s in form.secoes for q in s.questoes}
    # Q28 filhos: se 0 → pula para q34
    assert qs["q28_num_filhos"].skip_to is not None
    # Q36-38 condicional: só mulheres cis (genero == 3)
    assert qs["q36_saude_feminina"].condicional is not None
    assert "genero" in qs["q36_saude_feminina"].condicional


def test_quest_adolescentes_tem_sublinhadas_em_V_VI():
    """Regra: se adolescente marca só sublinhadas em V/VI → não prossegue.
    Depende da flag is_sublinhado nas Options de V e VI."""
    form = FORMS["04"]
    qs_por_id = {q.id: q for s in form.secoes for q in s.questoes}
    v = qs_por_id["v_domicilio"]
    vi = qs_por_id["vi_escola"]
    assert any(op.is_sublinhado for op in v.opcoes), "V precisa ter opções sublinhadas"
    assert any(op.is_sublinhado for op in vi.opcoes), "VI precisa ter opções sublinhadas"


def test_schemas_serializaveis():
    """to_dict() deve funcionar para todos os formulários (alimenta o frontend)."""
    for tipo, form in FORMS.items():
        d = form.to_dict()
        assert d["tipo"] == tipo
        assert isinstance(d["secoes"], list)
        assert len(d["secoes"]) == len(form.secoes)

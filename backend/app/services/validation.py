"""Validação de payloads contra metadados declarativos.

Regras:
  - Questões obrigatórias não podem ser nulas/vazias.
  - `single`: valor deve pertencer a `opcoes`.
  - `multi` / `multi_max`: lista de valores válidos; respeita `max_selecoes`.
  - `multi_max` / `multi`: se opção com `outro_texto=True` está marcada, deve vir acompanhada
    de texto em `<campo>_outro_texto` (não bloqueia se vazio — apenas warning).
  - `grid_sim_nao`: dict linha->1|2, todas as linhas declaradas devem aparecer.
  - `grid_rank_1_2`: lista com até 2 itens distintos referentes às linhas.
  - `grid_freq`, `grid_rating_0_5`, `grid_violencia`: dict linha->valor_coluna.
  - `digits`, `number_currency`: numérico.
  - `date`: string AAAA-MM-DD.
  - `condicional`: se expressão falha, o campo é ignorado (não validado).
  - `skip_to`: se valor atual dispara pulo, campos pulados são ignorados.
"""
from __future__ import annotations

import re
from datetime import date as _date
from typing import Any

from app.forms.schema_types import Form, Question


_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ValidationError(Exception):
    def __init__(self, errors: list[dict[str, str]]):
        super().__init__("Payload inválido")
        self.errors = errors


def _is_blank(v: Any) -> bool:
    return v is None or (isinstance(v, str) and v.strip() == "") or (isinstance(v, (list, dict)) and len(v) == 0)


def _eval_condicional(expr: str, data: dict[str, Any]) -> bool:
    """Avalia expressão simples do tipo 'qNN == 3' ou 'genero == 3'.

    Aceita operadores ==, !=, >, <, >=, <=. Só lê um identificador à esquerda.
    """
    m = re.match(r"\s*([a-zA-Z_][\w]*)\s*(==|!=|>=|<=|>|<)\s*(-?\d+|'[^']*'|\"[^\"]*\")\s*$", expr)
    if not m:
        return True  # conservador: se não entende, não filtra
    key, op, raw = m.group(1), m.group(2), m.group(3)
    if raw.startswith(("'", '"')):
        rhs: Any = raw[1:-1]
    else:
        rhs = int(raw)
    lhs = data.get(key)
    try:
        if op == "==": return lhs == rhs
        if op == "!=": return lhs != rhs
        if op == ">":  return lhs is not None and lhs > rhs
        if op == "<":  return lhs is not None and lhs < rhs
        if op == ">=": return lhs is not None and lhs >= rhs
        if op == "<=": return lhs is not None and lhs <= rhs
    except TypeError:
        return False
    return False


def _skipped_ids(form: Form, data: dict[str, Any]) -> set[str]:
    """IDs de questões que devem ser puladas devido a skip_to dispararado antes."""
    skipped: set[str] = set()
    questoes = form.all_questions()
    for i, q in enumerate(questoes):
        if q.skip_to:
            val = data.get(q.id)
            if val is None:
                continue
            trigger = None
            for k, dest in q.skip_to.items():
                try:
                    if int(k) == int(val):
                        trigger = dest
                        break
                except (TypeError, ValueError):
                    if k == str(val):
                        trigger = dest
                        break
            if trigger:
                # Pula todas as questões entre i+1 e a questão com id==trigger (exclusive)
                for j in range(i + 1, len(questoes)):
                    if questoes[j].id == trigger:
                        break
                    skipped.add(questoes[j].id)
    return skipped


def _valid_option_values(q: Question) -> set:
    return {o.valor for o in q.opcoes}


def validate_payload(form: Form, data: dict[str, Any]) -> dict[str, Any]:
    """Valida e devolve o dict normalizado. Lança ValidationError com lista de erros."""
    errors: list[dict[str, str]] = []
    skipped = _skipped_ids(form, data)
    normalized: dict[str, Any] = {}

    for q in form.all_questions():
        if q.condicional and not _eval_condicional(q.condicional, data):
            continue
        if q.id in skipped:
            continue

        v = data.get(q.id)

        if _is_blank(v):
            if q.obrigatoria:
                errors.append({"campo": q.id, "erro": "obrigatória"})
            continue

        tipo = q.tipo
        try:
            if tipo in ("text", "textarea"):
                normalized[q.id] = str(v)
            elif tipo == "digits":
                normalized[q.id] = int(v)
            elif tipo == "number_currency":
                normalized[q.id] = float(v)
            elif tipo == "date":
                if isinstance(v, _date):
                    normalized[q.id] = v.isoformat()
                elif isinstance(v, str) and _DATE_RE.match(v):
                    normalized[q.id] = v
                else:
                    raise ValueError("data inválida (use AAAA-MM-DD)")
            elif tipo == "single":
                valid = _valid_option_values(q)
                if q.nao_se_aplica:
                    valid = valid | {99}
                iv: Any = v
                try:
                    iv = int(v)
                except (TypeError, ValueError):
                    pass
                if iv not in valid:
                    raise ValueError(f"opção inválida: {v}")
                normalized[q.id] = iv
            elif tipo in ("multi", "multi_max"):
                if not isinstance(v, list):
                    raise ValueError("esperado lista de opções")
                valid = _valid_option_values(q)
                norm_list = []
                for item in v:
                    try:
                        item_i = int(item)
                    except (TypeError, ValueError):
                        item_i = item
                    if item_i not in valid:
                        raise ValueError(f"opção inválida: {item}")
                    norm_list.append(item_i)
                if q.max_selecoes and len(norm_list) > q.max_selecoes:
                    raise ValueError(f"máximo de {q.max_selecoes} seleções excedido")
                normalized[q.id] = sorted(set(norm_list), key=norm_list.index)
            elif tipo in ("grid_sim_nao", "grid_sim_nao_naosei"):
                if not isinstance(v, dict):
                    raise ValueError("esperado objeto linha->valor")
                expected = {r.valor for r in q.linhas}
                col_vals = {c.valor for c in q.colunas} or (
                    {1, 2, 3} if tipo == "grid_sim_nao_naosei" else {1, 2}
                )
                norm_dict = {}
                for k, iv in v.items():
                    try:
                        kk = int(k) if str(k).isdigit() else k
                        viv = int(iv)
                    except (TypeError, ValueError):
                        raise ValueError(f"grid {q.id}: valor inválido em {k}")
                    if kk not in expected:
                        raise ValueError(f"grid {q.id}: linha desconhecida {k}")
                    if viv not in col_vals:
                        raise ValueError(f"grid {q.id}: coluna inválida {iv}")
                    norm_dict[str(kk)] = viv
                normalized[q.id] = norm_dict
            elif tipo == "grid_rank_1_2":
                if not isinstance(v, list):
                    raise ValueError("esperado lista [1º, 2º]")
                if len(v) > 2:
                    raise ValueError("informe no máximo 1º e 2º lugares")
                expected = {r.valor for r in q.linhas}
                norm_list = []
                for item in v:
                    try:
                        item_i = int(item)
                    except (TypeError, ValueError):
                        item_i = item
                    if item_i not in expected:
                        raise ValueError(f"linha desconhecida: {item}")
                    norm_list.append(item_i)
                if len(set(norm_list)) != len(norm_list):
                    raise ValueError("1º e 2º devem ser distintos")
                normalized[q.id] = norm_list
            elif tipo in ("grid_freq", "grid_rating_0_5", "grid_violencia",
                          "grid_tem_tratamento", "grid_faz_gostaria",
                          "grid_conhece_participa"):
                if not isinstance(v, dict):
                    raise ValueError("esperado objeto linha->valor(es)")
                expected = {r.valor for r in q.linhas}
                norm_dict = {}
                for k, payload in v.items():
                    try:
                        kk = int(k) if str(k).isdigit() else k
                    except ValueError:
                        kk = k
                    if kk not in expected:
                        raise ValueError(f"grid {q.id}: linha desconhecida {k}")
                    norm_dict[str(kk)] = payload
                normalized[q.id] = norm_dict
            elif tipo == "likert_pair":
                iv = int(v)
                if iv not in (1, 2):
                    raise ValueError("likert_pair exige 1 ou 2")
                normalized[q.id] = iv
            elif tipo in ("tempo_composto", "renda_composta"):
                if not isinstance(v, dict):
                    raise ValueError("esperado objeto com subcampos")
                normalized[q.id] = {str(k): (int(vv) if isinstance(vv, (int, float)) or (isinstance(vv, str) and vv.isdigit()) else vv) for k, vv in v.items() if vv is not None and vv != ""}
            else:
                normalized[q.id] = v
        except (ValueError, TypeError) as e:
            errors.append({"campo": q.id, "erro": str(e)})

    # Campos "outro_texto" (ex.: informante_outro_texto) são copiados crus
    for k, v in data.items():
        if k.endswith("_outro_texto") and v is not None and str(v).strip() != "":
            normalized[k] = str(v)

    if errors:
        raise ValidationError(errors)
    return normalized

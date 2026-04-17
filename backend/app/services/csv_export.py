"""Flatten dos payloads JSON de submissions para CSV estável.

Regras:
  - Um CSV por tipo de instrumento (colunas dependem do schema).
  - Metadata: numero, data_entrevista, entrevistador, supervisor, facilitador,
    status, created_at.
  - Escalares: uma coluna por questão (id da questão).
  - multi / multi_max: uma coluna booleana por opção (`<qid>__opt_<valor>`).
  - grid_sim_nao / grid_sim_nao_naosei: uma coluna por linha (`<qid>__l<valor>`).
  - grid_rank_1_2: duas colunas `<qid>__1` e `<qid>__2`.
  - grid_freq / grid_rating_0_5 / grid_violencia / grid_tem_tratamento /
    grid_faz_gostaria / grid_conhece_participa: uma coluna por (linha, coluna).
  - tempo_composto / renda_composta: uma coluna por subcampo.
  - Campos `<qid>_outro_texto` sempre geram uma coluna.
"""
from __future__ import annotations

import csv
import io
import json
from typing import Iterable

from app.forms.schema_types import Form, Question


def _columns_for_question(q: Question) -> list[str]:
    t = q.tipo
    if t in ("multi", "multi_max"):
        cols = [f"{q.id}__opt_{o.valor}" for o in q.opcoes]
        if any(o.outro_texto for o in q.opcoes):
            cols.append(f"{q.id}_outro_texto")
        return cols
    if t in ("grid_sim_nao", "grid_sim_nao_naosei"):
        return [f"{q.id}__l{r.valor}" for r in q.linhas]
    if t == "grid_rank_1_2":
        return [f"{q.id}__1", f"{q.id}__2"]
    if t in ("grid_freq", "grid_rating_0_5", "grid_violencia",
             "grid_tem_tratamento", "grid_faz_gostaria", "grid_conhece_participa"):
        cols = []
        default_cols = q.colunas or []
        for r in q.linhas:
            if default_cols:
                for c in default_cols:
                    cols.append(f"{q.id}__l{r.valor}__{c.valor}")
            else:
                cols.append(f"{q.id}__l{r.valor}")
        return cols
    if t in ("tempo_composto", "renda_composta"):
        sub = q.subcampos or []
        return [f"{q.id}__{s['id']}" for s in sub] or [q.id]
    # escalares
    cols = [q.id]
    if any(o.outro_texto for o in q.opcoes):
        cols.append(f"{q.id}_outro_texto")
    return cols


def build_header(form: Form) -> list[str]:
    base = ["numero", "data_entrevista", "entrevistador", "supervisor",
            "facilitador", "status", "created_at"]
    for q in form.all_questions():
        base.extend(_columns_for_question(q))
    # dedup mantendo ordem
    seen, out = set(), []
    for c in base:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def _row_for_submission(form: Form, sub_meta: dict, payload: dict) -> dict[str, str]:
    row: dict[str, str] = {
        "numero": str(sub_meta.get("numero", "")),
        "data_entrevista": sub_meta.get("data_entrevista") or "",
        "entrevistador": sub_meta.get("entrevistador") or "",
        "supervisor": sub_meta.get("supervisor") or "",
        "facilitador": sub_meta.get("facilitador") or "",
        "status": sub_meta.get("status") or "",
        "created_at": sub_meta.get("created_at") or "",
    }
    for q in form.all_questions():
        v = payload.get(q.id)
        t = q.tipo
        if t in ("multi", "multi_max"):
            selected = set(v or [])
            for o in q.opcoes:
                row[f"{q.id}__opt_{o.valor}"] = "1" if o.valor in selected else "0"
            if any(o.outro_texto for o in q.opcoes):
                row[f"{q.id}_outro_texto"] = payload.get(f"{q.id}_outro_texto", "") or ""
        elif t in ("grid_sim_nao", "grid_sim_nao_naosei"):
            d = v or {}
            for r in q.linhas:
                row[f"{q.id}__l{r.valor}"] = str(d.get(str(r.valor), d.get(r.valor, "")))
        elif t == "grid_rank_1_2":
            lst = v or []
            row[f"{q.id}__1"] = str(lst[0]) if len(lst) > 0 else ""
            row[f"{q.id}__2"] = str(lst[1]) if len(lst) > 1 else ""
        elif t in ("grid_freq", "grid_rating_0_5", "grid_violencia",
                   "grid_tem_tratamento", "grid_faz_gostaria", "grid_conhece_participa"):
            d = v or {}
            for r in q.linhas:
                cell = d.get(str(r.valor), d.get(r.valor))
                if q.colunas and isinstance(cell, dict):
                    for c in q.colunas:
                        row[f"{q.id}__l{r.valor}__{c.valor}"] = str(cell.get(str(c.valor), cell.get(c.valor, "")))
                else:
                    row[f"{q.id}__l{r.valor}"] = "" if cell is None else str(cell)
        elif t in ("tempo_composto", "renda_composta"):
            d = v or {}
            for s in (q.subcampos or []):
                row[f"{q.id}__{s['id']}"] = "" if d.get(s["id"]) is None else str(d.get(s["id"]))
            if not (q.subcampos or []):
                row[q.id] = "" if v is None else str(v)
        else:
            row[q.id] = "" if v is None else str(v)
            if any(o.outro_texto for o in q.opcoes):
                row[f"{q.id}_outro_texto"] = payload.get(f"{q.id}_outro_texto", "") or ""
    return row


def submissions_to_csv(form: Form, submissions: Iterable[tuple[dict, dict]]) -> str:
    """Recebe iterável de (meta, payload) e devolve CSV como string UTF-8 com BOM-ready."""
    header = build_header(form)
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=header, extrasaction="ignore")
    writer.writeheader()
    for meta, payload in submissions:
        if isinstance(payload, str):
            payload = json.loads(payload)
        writer.writerow(_row_for_submission(form, meta, payload))
    return buf.getvalue()

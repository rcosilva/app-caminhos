"""Claude Vision — pré-preenchimento de formulário a partir de PDF escaneado.

Fluxo:
  1) Converte cada página do PDF em PNG (pypdfium2) ao DPI configurado.
  2) Monta prompt a partir dos metadados do formulário (perguntas + opções).
  3) Chama `messages.create` com as imagens.
  4) Espera JSON estrito como resposta — extrai e devolve o dict.

Se a API key não estiver configurada, lança RuntimeError.
"""
from __future__ import annotations

import base64
import io
import json
import re
from pathlib import Path
from typing import Any

from app.forms.schema_types import Form, Question


def _question_summary(q: Question) -> dict[str, Any]:
    """Resumo compacto da questão para o prompt."""
    out: dict[str, Any] = {"id": q.id, "texto": q.texto, "tipo": q.tipo}
    if q.opcoes:
        out["opcoes"] = [{"valor": o.valor, "label": o.label} for o in q.opcoes]
    if q.linhas:
        out["linhas"] = [{"valor": r.valor, "label": r.label} for r in q.linhas]
    if q.colunas:
        out["colunas"] = [{"valor": c.valor, "label": c.label} for c in q.colunas]
    if q.max_selecoes:
        out["max_selecoes"] = q.max_selecoes
    if q.subcampos:
        out["subcampos"] = q.subcampos
    return out


def build_prompt(form: Form) -> str:
    schema = [_question_summary(q) for q in form.all_questions()]
    instrucoes = (
        "Você recebe as imagens de um formulário em papel preenchido à mão.\n"
        f"Formulário: {form.titulo} (código {form.tipo}).\n"
        "Objetivo: extrair TODAS as respostas visíveis e devolver JSON ESTRITO.\n\n"
        "Regras de saída:\n"
        "- Responda apenas com um bloco JSON, sem markdown, sem comentários.\n"
        "- Use chaves = id das questões (fornecidas no schema).\n"
        "- Questões `single`: responda com o `valor` numérico da opção marcada.\n"
        "- Questões `multi` / `multi_max`: lista de `valor`s das opções marcadas.\n"
        "- Questões `grid_sim_nao`: objeto {linha: 1|2}.\n"
        "- Questões `grid_rank_1_2`: lista [valor_1º, valor_2º].\n"
        "- Questões `grid_freq`, `grid_rating_0_5`, `grid_violencia`: objeto {linha: valor_coluna}.\n"
        "- Datas em AAAA-MM-DD. Campos em branco => omita a chave (não invente).\n"
        "- Se houver campo 'Outro. Qual?' preenchido, inclua `<id>_outro_texto`.\n"
        "- Se algum item estiver ilegível, omita-o; não preencha a palpite.\n\n"
        "Schema das questões (JSON):\n" + json.dumps(schema, ensure_ascii=False)
    )
    return instrucoes


def render_pdf_to_images(pdf_path: str | Path, dpi: int = 200) -> list[bytes]:
    """Renderiza todas as páginas do PDF em PNG (bytes)."""
    import pypdfium2 as pdfium

    pdf = pdfium.PdfDocument(str(pdf_path))
    scale = dpi / 72.0
    images: list[bytes] = []
    try:
        for page in pdf:
            pil = page.render(scale=scale).to_pil()
            buf = io.BytesIO()
            pil.save(buf, format="PNG", optimize=True)
            images.append(buf.getvalue())
    finally:
        pdf.close()
    return images


def _extract_json(text: str) -> dict[str, Any]:
    # Tenta parse direto
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    # Remove cercas de código ```json ... ```
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if m:
        return json.loads(m.group(1))
    # Último recurso: primeiro objeto {..}
    m = re.search(r"\{.*\}", text, re.DOTALL)
    if m:
        return json.loads(m.group(0))
    raise ValueError("Resposta do modelo não continha JSON válido")


def prefill_from_scan(
    form: Form,
    pdf_path: str | Path,
    api_key: str,
    model: str = "claude-sonnet-4-5",
    dpi: int = 200,
    max_tokens: int = 4096,
) -> dict[str, Any]:
    """Chama Claude Vision e retorna o dict pré-preenchido."""
    if not api_key:
        raise RuntimeError("API key da Anthropic não configurada")
    from anthropic import Anthropic

    images = render_pdf_to_images(pdf_path, dpi=dpi)
    if not images:
        raise RuntimeError("PDF sem páginas renderizáveis")

    content: list[dict[str, Any]] = []
    for img in images:
        content.append({
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": "image/png",
                "data": base64.b64encode(img).decode("ascii"),
            },
        })
    content.append({"type": "text", "text": build_prompt(form)})

    client = Anthropic(api_key=api_key)
    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": content}],
    )
    text = "".join(
        block.text for block in resp.content if getattr(block, "type", None) == "text"
    )
    return _extract_json(text)

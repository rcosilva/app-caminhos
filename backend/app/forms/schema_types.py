"""Dataclasses que descrevem a estrutura de cada formulário.

Tipos de questão suportados (campo `tipo`):
  - text              : texto livre curto
  - textarea          : texto livre longo
  - digits            : número inteiro (ex.: idade, tempo em anos)
  - date              : data
  - single            : escolha única (radio), com `opcoes`
  - multi             : escolha múltipla (checkbox), sem limite
  - multi_max         : escolha múltipla com limite (`max_selecoes`)
  - number_currency   : valor monetário (R$)
  - grid_sim_nao      : grade com linhas e colunas Sim/Não por linha
  - grid_rank_1_2     : grade onde o respondente marca 1º e 2º lugar entre as linhas
  - grid_freq         : grade com frequência (Todo dia / 1x por semana / De vez em quando / Não)
  - grid_rating_0_5   : grade de avaliação 0-5 + checkbox "não conhece"
  - likert_pair       : par Likert (ex.: Com desconfiança / Sem desconfiança)
  - grid_sim_nao_naosei : grade Sim/Não/Não sei por linha
  - grid_tem_tratamento : grade com colunas "Tem" e "Faz tratamento" (independentes)
  - grid_faz_gostaria   : grade com colunas "O que faz" e "O que gostaria de fazer"
  - grid_violencia      : grade com 3 colunas mutuamente exclusivas (uma/poucas, muitas, nunca)
  - grid_conhece_participa : grade Conhece/Participa (pares sim/não independentes)
  - tempo_composto     : número composto (anos, meses, semanas) — campos inteiros independentes
  - renda_composta     : uma de três alternativas (por dia/semana/mês) com valor
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass
class Option:
    valor: int | str
    label: str
    outro_texto: bool = False         # se marcado, revela campo texto "Qual?"
    is_sublinhado: bool = False       # flag usada na regra do adolescente (V/VI)


@dataclass
class GridRow:
    valor: int | str
    label: str
    outro_texto: bool = False


@dataclass
class GridColumn:
    valor: int | str
    label: str


@dataclass
class Question:
    id: str
    texto: str
    tipo: str
    opcoes: list[Option] = field(default_factory=list)
    linhas: list[GridRow] = field(default_factory=list)
    colunas: list[GridColumn] = field(default_factory=list)
    max_selecoes: int | None = None
    nao_se_aplica: bool = False
    instrucao_entrevistador: str | None = None   # ex.: "NÃO LER AS OPÇÕES"
    obrigatoria: bool = False
    skip_to: dict[str, str] | None = None        # ex.: {"2": "34"} -> se valor==2 pula para q34
    condicional: str | None = None               # expressão simples: "q28 > 0", "genero == 3"
    subcampos: list[dict] | None = None          # para tempo_composto/renda_composta: [{id,label,unidade}]


@dataclass
class Section:
    id: str
    titulo: str
    descricao: str | None = None
    questoes: list[Question] = field(default_factory=list)


@dataclass
class Form:
    tipo: str                 # '01' .. '04'
    codigo_instrumento: int   # mesmo valor numérico (1..4) que aparece no PDF
    titulo: str
    secoes: list[Section]

    def all_questions(self) -> list[Question]:
        return [q for s in self.secoes for q in s.questoes]

    def to_dict(self) -> dict[str, Any]:
        """Serialização JSON-friendly (para enviar ao frontend)."""
        return asdict(self)

"""Blocos reutilizáveis de metadados.

Todos os 4 instrumentos compartilham: cabeçalho, Seção I (Local), Seção II (Identificação),
Seção III (Cor/Raça) e Seção IV (Gênero). Questionário amostral dos ADULTOS usa a ficha
cadastral adultos; do adolescente usa a ficha cadastral crianças (que adiciona V/VI/VII).
"""
from __future__ import annotations

from copy import deepcopy

from app.forms.schema_types import Option, Question, Section


def cabecalho() -> Section:
    return Section(
        id="cabecalho",
        titulo="Preencher após a entrevista",
        questoes=[
            Question(id="data_entrevista", texto="Data", tipo="date", obrigatoria=True),
            Question(id="entrevistador", texto="Entrevistador", tipo="text", obrigatoria=True),
            Question(id="supervisor", texto="Supervisor", tipo="text"),
            Question(id="facilitador", texto="Facilitador", tipo="text"),
            Question(
                id="informante", texto="Informante", tipo="single",
                opcoes=[
                    Option(1, "O próprio"),
                    Option(2, "Amigo(a)"),
                    Option(3, "Familiar"),
                    Option(4, "Companheiro(a)"),
                    Option(5, "Outro", outro_texto=True),
                ],
                obrigatoria=True,
            ),
            Question(
                id="dia_semana", texto="Dia da semana", tipo="single",
                opcoes=[
                    Option(1, "Domingo"), Option(2, "Segunda"), Option(3, "Terça"),
                    Option(4, "Quarta"), Option(5, "Quinta"), Option(6, "Sexta"),
                    Option(7, "Sábado"),
                ],
                obrigatoria=True,
            ),
            Question(
                id="turno", texto="Turno", tipo="single",
                opcoes=[Option(1, "Manhã"), Option(2, "Tarde"), Option(3, "Noite")],
                obrigatoria=True,
            ),
            Question(
                id="status_entrevistado",
                texto="O entrevistado / A pessoa que foi consultada para responder",
                tipo="single",
                opcoes=[
                    Option(1, "Respondeu a ficha cadastral"),
                    Option(2, "Não respondeu a ficha cadastral, pois estava desorientado (álcool, drogas, saúde mental)"),
                    Option(3, "Não respondeu a ficha cadastral, pois estava dormindo"),
                    Option(4, "Não respondeu a ficha cadastral, pois apresentava comportamento agressivo e/ou hostil ao entrevistador"),
                    Option(5, "Negou-se a responder a ficha cadastral, pois não quis participar da pesquisa"),
                ],
                obrigatoria=True,
            ),
        ],
    )


def secao_I_local() -> Section:
    return Section(
        id="I",
        titulo="I – Local da entrevista",
        questoes=[
            Question(id="bairro", texto="Bairro", tipo="text", obrigatoria=True),
            Question(id="regiao_op", texto="Região OP", tipo="text"),
            Question(id="rua_ref", texto="Rua/Praça/Ponto de Referência/Instituição", tipo="text"),
            Question(id="numero_local", texto="Nº", tipo="digits"),
        ],
    )


def secao_II_identificacao() -> Section:
    return Section(
        id="II",
        titulo="II – Identificação do entrevistado",
        questoes=[
            Question(id="nome", texto="Nome/Nome Social (sem abreviações)", tipo="text", obrigatoria=True),
            Question(id="apelido", texto="Apelido", tipo="text"),
            Question(id="data_nascimento", texto="Data de nascimento", tipo="date"),
            Question(id="idade", texto="Idade", tipo="digits"),
            Question(id="nome_mae", texto="Nome da mãe (sem abreviações)", tipo="text"),
        ],
    )


def secao_III_cor_raca() -> Section:
    return Section(
        id="III",
        titulo="III – Cor/Raça",
        questoes=[
            Question(
                id="cor_raca",
                texto="Em relação à cor/raça, como você se identifica?",
                tipo="single",
                instrucao_entrevistador="LER AS OPÇÕES",
                opcoes=[
                    Option(1, "Branco(a)"),
                    Option(2, "Preto(a)"),
                    Option(3, "Pardo(a)"),
                    Option(4, "Amarelo(a)"),
                    Option(5, "Indígena"),
                    Option(6, "Não identificado/Não respondeu"),
                ],
                obrigatoria=True,
            ),
        ],
    )


def secao_IV_genero() -> Section:
    return Section(
        id="IV",
        titulo="IV – Gênero",
        questoes=[
            Question(
                id="genero",
                texto="Em relação ao gênero, como você se identifica?",
                tipo="single",
                instrucao_entrevistador="LER AS OPÇÕES",
                opcoes=[
                    Option(1, "Homem"),
                    Option(2, "Homem trans"),
                    Option(3, "Mulher"),
                    Option(4, "Mulher trans"),
                    Option(5, "Não-binário"),
                    Option(6, "Travesti"),
                    Option(7, "Não identificado/Não respondeu"),
                ],
                obrigatoria=True,
            ),
        ],
    )


# ---- Blocos exclusivos da Ficha das Crianças (também usados no Q. Adolescentes) ----

def secao_V_domicilio() -> Section:
    return Section(
        id="V",
        titulo="V – Domicílio",
        descricao="Onde você dorme ou costuma dormir? (NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS)",
        questoes=[
            Question(
                id="v_domicilio",
                texto="Onde você dorme ou costuma dormir?",
                tipo="multi_max",
                max_selecoes=3,
                instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
                opcoes=[
                    Option(1, "Praças/Parques"),
                    Option(2, "Pontes/Viadutos"),
                    Option(3, "Casas e prédios abandonados/Mocós"),
                    Option(4, "Calçadas/Marquises/Abas"),
                    Option(5, "Hotéis/Pensão/Pousada"),
                    Option(6, "Abrigo"),
                    Option(7, "Ocupações"),
                    # Sublinhadas (indicam criança/adolescente NÃO em situação de rua)
                    Option(8, "Em minha casa", is_sublinhado=True),
                    Option(9, "Na casa de parentes/amigos", is_sublinhado=True),
                    Option(10, "Outro local", outro_texto=True),
                ],
                obrigatoria=True,
            ),
        ],
    )


def secao_VI_escola() -> Section:
    return Section(
        id="VI",
        titulo="VI – Escola",
        questoes=[
            Question(
                id="vi_escola",
                texto="Atualmente você:",
                tipo="single",
                instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
                opcoes=[
                    # Sublinhadas: criança não em situação de rua
                    Option(1, "Vai à escola todos os dias", is_sublinhado=True),
                    Option(2, "Vai à escola às vezes"),
                    Option(3, "Não vai à escola"),
                    Option(4, "Concluiu o Ensino Médio", is_sublinhado=True),
                ],
                obrigatoria=True,
            ),
        ],
    )


def secao_VII_moradores() -> Section:
    return Section(
        id="VII",
        titulo="VII – Moradores",
        questoes=[
            Question(
                id="vii_moradores",
                texto="Com quem você mora?",
                tipo="multi",
                instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR AS ALTERNATIVAS INDICADAS",
                opcoes=[
                    Option(1, "Pais ou madrasta/padrasto"),
                    Option(2, "Familiares", outro_texto=True),  # "Quem?"
                    Option(3, "Adultos sem vínculos familiares"),
                    Option(4, "Companheiro(a)"),
                    Option(5, "Amigos(as)/Companheiros(as) de rua"),
                    Option(6, "Abrigo"),
                    Option(7, "Outro", outro_texto=True),
                    Option(8, "Sozinho"),
                ],
            ),
        ],
    )


def ficha_adultos_sections() -> list[Section]:
    return [cabecalho(), secao_I_local(), secao_II_identificacao(),
            secao_III_cor_raca(), secao_IV_genero()]


def ficha_criancas_sections() -> list[Section]:
    return ficha_adultos_sections() + [secao_V_domicilio(), secao_VI_escola(), secao_VII_moradores()]

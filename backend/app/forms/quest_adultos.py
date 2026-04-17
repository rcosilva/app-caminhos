"""Instrumento 03 — Questionário Amostral dos Adultos (11 páginas, 73 questões).

Estrutura: ficha cadastral adultos (cabeçalho + I-IV) + seção VIII com as 73 questões
numeradas. Após a q71, há um bloco final com q72 (status final da entrevista) e
q73 (intercorrências).
"""
from app.forms._comum import ficha_adultos_sections
from app.forms.schema_types import Form, GridColumn, GridRow, Option, Question, Section


# ---------- Opções frequentes reaproveitadas ----------

_SIM_NAO = [GridColumn(1, "Sim"), GridColumn(2, "Não")]
_SIM_NAO_NAOSEI = [GridColumn(1, "Sim"), GridColumn(2, "Não"), GridColumn(3, "Não sei")]
_FREQ_COLS = [
    GridColumn(1, "Todo dia"),
    GridColumn(2, "1x por semana"),
    GridColumn(3, "De vez em quando"),
    GridColumn(4, "Não"),
]
_VIOLENCIA_COLS = [
    GridColumn(1, "Sim, uma ou poucas vezes"),
    GridColumn(2, "Sim, muitas vezes"),
    GridColumn(3, "Nunca"),
]


# ---------- Questões ----------

def _questoes() -> list[Question]:
    Q: list[Question] = []

    Q.append(Question(
        id="q1_nasceu", texto="1. Onde nasceu?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "POA"),
            Option(2, "Região Metropolitana"),
            Option(3, "Interior do estado"),
            Option(4, "Outro estado", outro_texto=True),
            Option(5, "Outro país", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q2_tempo_poa", texto="2. Há quanto tempo você vive em Porto Alegre?",
        tipo="tempo_composto",
        subcampos=[
            {"id": "anos", "label": "anos", "unidade": "ano(s)"},
            {"id": "meses", "label": "meses", "unidade": "mês(es)"},
        ],
    ))

    Q.append(Question(
        id="q2a_antes_poa", texto="2a. Onde morava antes de vir a Porto Alegre?",
        tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        nao_se_aplica=True,
        opcoes=[
            Option(1, "Região Metropolitana"),
            Option(2, "Interior do estado"),
            Option(3, "Outro estado", outro_texto=True),
            Option(4, "Outro país", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q3_documentos",
        texto="3. Vou listar alguns documentos, me diga, por favor, quais você tem ou já fez:",
        tipo="grid_sim_nao",
        instrucao_entrevistador="LER AS OPÇÕES",
        colunas=_SIM_NAO,
        linhas=[
            GridRow("a", "Carteira de Identidade Nacional (CIN)"),
            GridRow("b", "CPF"),
            GridRow("c", "Carteira de Trabalho"),
            GridRow("d", "Título de Eleitor"),
            GridRow("e", "Certidão de Nascimento"),
            GridRow("f", "Certidão de Casamento ou de União Estável"),
            GridRow("g", "CNH (Carteira de Motorista)"),
            GridRow("h", "Cartão SUS"),
            GridRow("i", "Cadastro Único (NIS)"),
        ],
    ))

    Q.append(Question(
        id="q4_estudando", texto="4. Você está estudando atualmente?", tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q5_serie",
        texto="5. Qual série/ano você está estudando ou estudou?",
        tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "1º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(2, "2º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(3, "3º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(4, "4º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(5, "5º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(6, "6º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(7, "7º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(8, "8º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(9, "9º Ano/Série do Ensino Fundamental/Primeiro Grau"),
            Option(10, "1º Ano do Ensino Médio/Segundo Grau"),
            Option(11, "2º Ano do Ensino Médio/Segundo Grau"),
            Option(12, "3º Ano do Ensino Médio/Segundo Grau"),
            Option(13, "Faculdade/Universidade, mas não me formei"),
            Option(14, "Faculdade/Universidade concluída"),
            Option(15, "Nunca Estudei"),
            Option(16, "Não lembro/Não Sei"),
        ],
    ))

    Q.append(Question(
        id="q5a_completou_primeiro_grau", texto="8a. Completou o primeiro grau?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q6a_ler_avisos", texto="6a. Você consegue ler avisos simples e mensagens?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[Option(1, "Sim, sem dificuldade"), Option(2, "Sim, com dificuldade"),
                Option(3, "Não consigo")],
    ))

    Q.append(Question(
        id="q6b_preencher_ficha", texto="6b. Você consegue preencher ficha simples?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[Option(1, "Sim, sem dificuldade"), Option(2, "Sim, com dificuldade"),
                Option(3, "Não consigo")],
    ))

    Q.append(Question(
        id="q7_tempo_rua", texto="7. Há quanto tempo você está na rua?",
        tipo="tempo_composto",
        subcampos=[
            {"id": "anos", "label": "anos", "unidade": "ano(s)"},
            {"id": "meses", "label": "meses", "unidade": "mês(es)"},
            {"id": "semanas", "label": "semanas", "unidade": "semana(s)"},
        ],
    ))

    Q.append(Question(
        id="q8_dorme",
        texto="8. Em que tipo de local você dorme com mais frequência?",
        tipo="grid_rank_1_2",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR COM X O 1º E 2º LUGAR",
        linhas=[
            GridRow(1, "Praças/Parques"),
            GridRow(2, "Pontes/Viadutos"),
            GridRow(3, "Casas e prédios abandonados/Mocós"),
            GridRow(4, "Calçadas/Marquises/Abas"),
            GridRow(5, "Hotéis/Pensão/Pousada"),
            GridRow(6, "Albergue"),
            GridRow(7, "Abrigo"),
            GridRow(8, "Em minha casa"),
            GridRow(9, "Na casa de parentes/amigos"),
            GridRow(10, "Ocupações"),
            GridRow(11, "Outro local", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q9_acordado",
        texto="9. Onde você passa mais tempo quando está acordado?",
        tipo="grid_rank_1_2",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR O 1º E 2º LUGARES",
        linhas=[
            GridRow(1, "Praças/Parques"),
            GridRow(2, "Pontes/Viadutos"),
            GridRow(3, "Beira do rio"),
            GridRow(4, "Sinaleira"),
            GridRow(5, "Estacionamento"),
            GridRow(6, "Rodoviária"),
            GridRow(7, "Terminal de ônibus"),
            GridRow(8, "Calçadas/Marquises/Abas"),
            GridRow(9, "Em frente a comércio (Supermercados/Lojas/Restaurantes)"),
            GridRow(10, "Pelas ruas/perambulando/trabalhando"),
            GridRow(11, "Centro POP"),
            GridRow(12, "Rede de Atendimento (CRAS/CREAS)"),
            GridRow(13, "Tele-centros/Lan House"),
            GridRow(14, "CAPS AD"),
            GridRow(15, "Sanatório"),
            GridRow(16, "EPA (EMEF Porto Alegre) ou outras escolas"),
            GridRow(17, "Serviço de Convivência e Fortalecimento de Vínculos (Ilê Mulher)"),
            GridRow(18, "Ocupações"),
            GridRow(19, "Rede de Acolhimento (Abrigos/Casas de passagem)"),
            GridRow(20, "Outro local", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q10_refeicao",
        texto="10. Onde você faz a refeição mais importante do dia?",
        tipo="grid_rank_1_2",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR O 1º E O 2º LUGAR",
        linhas=[
            GridRow(1, "Igreja/Instituição Religiosa"),
            GridRow(2, "Abrigo"),
            GridRow(3, "Albergue"),
            GridRow(4, "Restaurante Popular (Bandejão)"),
            GridRow(5, "Compra com seu próprio dinheiro"),
            GridRow(6, "Na rua, quando ganha das pessoas"),
            GridRow(7, "Sopão da Getúlio ou marmitas e lanches distribuídos por entidades"),
            GridRow(8, "Centro POP"),
            GridRow(9, "EPA (EMEF Porto Alegre) ou outras escolas"),
            GridRow(10, "Na rua, em troca de trabalho"),
            GridRow(11, "Doação de restaurantes/bares"),
            GridRow(12, "Macaquinho (Sacola pendurada com comida)"),
            GridRow(13, "Cozinha Solidária/Comunitária"),
            GridRow(14, "Na minha casa ou na casa de parentes/amigos"),
            GridRow(15, "Outro local", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q11_higiene",
        texto="11. Onde normalmente realiza a sua higiene pessoal (lavar-se/tomar banho) e faz xixi e cocô?",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Banheiro público"),
            Option(2, "Rio/córregos/arroios"),
            Option(3, "Lugares públicos (ruas, praças, calçadas)"),
            Option(4, "Casa (onde moro) ou na casa de parentes/amigos"),
            Option(5, "Albergue"),
            Option(6, "Abrigos"),
            Option(7, "Centro POP"),
            Option(8, "EPA (EMEF Porto Alegre) ou outras escolas"),
            Option(9, "Estabelecimentos comerciais"),
            Option(10, "Banho solidário"),
            Option(11, "Não toma banho"),
            Option(12, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q12_servicos",
        texto="12. Quais dessas instituições/serviços você costuma procurar/usar com frequência?",
        tipo="grid_sim_nao", instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X",
        colunas=_SIM_NAO,
        linhas=[
            GridRow(1, "Instituições religiosas"),
            GridRow(2, "Abrigos"),
            GridRow(3, "Albergues"),
            GridRow(4, "Centro POP"),
            GridRow(5, "Restaurante Popular (Bandejão)"),
            GridRow(6, "Consultório na Rua"),
            GridRow(7, "Unidade Básica de Saúde (UBS)"),
            GridRow(8, "Unidade de Pronto Atendimento (UPA)"),
            GridRow(9, "Ação Rua (SEAS, Serviço de Abordagem)"),
            GridRow(10, "CAPS"),
            GridRow(11, "Rede de Atendimento (CRAS/CREAS)"),
            GridRow(12, "Sopão da Getúlio"),
            GridRow(13, "Defensoria Pública"),
            GridRow(14, "Cozinha Solidária/Comunitárias"),
            GridRow(15, "EPA (EMEF Porto Alegre) ou outras escolas"),
            GridRow(16, "Outro local", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q13_dificuldades_albergue",
        texto="13. Qual a maior dificuldade para frequentar albergues ou abrigos?",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Dificuldade em conseguir vagas"),
            Option(2, "Proibição de uso de álcool e/ou drogas"),
            Option(3, "Proibição de sexo"),
            Option(4, "Banho obrigatório"),
            Option(5, "Horários"),
            Option(6, "Falta de liberdade/Suspensão/Regras rígidas"),
            Option(7, "Não pode entrar com o(s) animal(is)"),
            Option(8, "Hostilidade interna/maus tratos/violência"),
            Option(9, "Falta de acessibilidade"),
            Option(10, "Preconceito (racismo, trans/homofobia)"),
            Option(11, "Não poder ficar com cônjuge ou familiares"),
            Option(12, "Não conhece albergues ou abrigos"),
            Option(13, "Não ter lugar para guardar meus equipamentos e pertences de trabalho"),
            Option(14, "Falta de higiene nos albergues ou abrigos"),
            Option(15, "Falta de segurança"),
            Option(16, "Outro", outro_texto=True),
            Option(17, "Não tenho dificuldade"),
        ],
    ))

    Q.append(Question(
        id="q14_profissao", texto="14. Tem alguma profissão?", tipo="single",
        skip_to={"2": "q17_sobrevivencia"},
        opcoes=[Option(1, "Sim", outro_texto=True), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q15_exerce_profissao", texto="15. Atualmente, está exercendo sua profissão?",
        tipo="single", skip_to={"1": "q17_sobrevivencia"},
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q16_motivo_nao_exerce",
        texto="16. Se não, por quê?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "Não tem documentos"),
            Option(2, "Não acha trabalho na sua profissão"),
            Option(3, "Não gosta da sua profissão"),
            Option(4, "Está doente"),
            Option(5, "Não pode mais trabalhar"),
            Option(6, "Não tem endereço fixo"),
            Option(7, "Por causa da idade"),
            Option(8, "Por preconceito por estar na rua"),
            Option(9, "Por ser egresso do sistema prisional"),
            Option(10, "Por ser PcD (Pessoa com deficiência)"),
            Option(11, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q17_sobrevivencia",
        texto="17. O que você faz para sobreviver (atividade principal)?",
        tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "Construção civil/pedreiro/pintor"),
            Option(2, "Lava/guarda carros/flanelinha"),
            Option(3, "Carga e descarga"),
            Option(4, "Vendedor de rua (jornais, balas/doces, pano de prato)"),
            Option(5, "Catador de materiais recicláveis"),
            Option(6, "Distribui panfletos"),
            Option(7, "Limpeza urbana/faxina"),
            Option(8, "Profissional do sexo"),
            Option(9, "Galpão de reciclagem"),
            Option(10, "Pede"),
            Option(11, "Bico/Biscate"),
            Option(12, "Manutenção de jardins e pátios/Cortador de grama"),
            Option(13, "Faço arte/artesanato/música/dança/malabares"),
            Option(14, "Recebo benefícios"),
            Option(15, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q18_sai_bairro", texto="18. Você sai do seu bairro para realizar essa atividade?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q19_carteira",
        texto="19. Já teve carteira assinada ou está trabalhando com carteira assinada?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim, trabalha com carteira assinada"),
            Option(2, "Sim, já trabalhou com carteira assinada"),
            Option(3, "Não, nunca trabalhou com carteira assinada"),
        ],
    ))

    Q.append(Question(
        id="q20_renda",
        texto="20. Somando tudo o que ganha, incluindo benefícios, qual a sua renda?",
        tipo="renda_composta",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E PREENCHER APENAS UMA DAS ALTERNATIVAS",
        subcampos=[
            {"id": "periodo", "label": "Período", "tipo": "single",
             "opcoes": [{"valor": 1, "label": "Por dia"},
                        {"valor": 2, "label": "Por semana"},
                        {"valor": 3, "label": "Por mês"}]},
            {"id": "valor", "label": "Valor (R$)", "tipo": "number"},
        ],
    ))

    Q.append(Question(
        id="q21_fez_curso",
        texto="21. Você já fez algum curso técnico ou de formação profissional (Artesanato, culinária, informática etc.)?",
        tipo="single",
        opcoes=[Option(1, "Sim", outro_texto=True), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q22_interesse_curso",
        texto="22. Você teria interesse em fazer algum curso técnico ou de formação profissional?",
        tipo="grid_sim_nao",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X",
        colunas=[GridColumn(1, "Tem interesse"), GridColumn(2, "Não tem interesse")],
        linhas=[
            GridRow(1, "Artesanato, corte e costura"),
            GridRow(2, "Atendimento ao público/Comércio"),
            GridRow(3, "Conserto ou manutenção de celular"),
            GridRow(4, "Construção civil, pintura, elétrica, hidráulica, carpintaria, serralheria"),
            GridRow(5, "Cozinha/Culinária"),
            GridRow(6, "Cuidador(a) de idosos ou doentes"),
            GridRow(7, "Cuidador infantil (Babá)"),
            GridRow(8, "Informática"),
            GridRow(9, "Limpeza em geral"),
            GridRow(10, "Organização/Decoração de eventos ou festas"),
            GridRow(11, "Serviços de beleza e estética (Manicure, Barbeiro/Cabeleireiro)"),
            GridRow(12, "Portaria ou segurança patrimonial"),
            GridRow(13, "Marcenaria ou montagem de móveis"),
            GridRow(14, "Outro", outro_texto=True),
            GridRow(15, "Não tem interesse"),
        ],
    ))

    Q.append(Question(
        id="q23_turno_curso",
        texto="23. Qual turno você preferiria para realizar algum curso?",
        tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        nao_se_aplica=True,
        opcoes=[
            Option(1, "Manhã"), Option(2, "Tarde"),
            Option(3, "Noite"), Option(4, "Qualquer turno"),
        ],
    ))

    Q.append(Question(
        id="q24_dificuldades_curso",
        texto="24. Quais as maiores dificuldades que você teria para participar/concluir um curso técnico ou de formação profissional?",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Falta de documentos"),
            Option(2, "Problema de saúde"),
            Option(3, "Cuidar de familiar ou amigo"),
            Option(4, "Falta de transporte"),
            Option(5, "Não ter onde deixar os meus pertences/animal"),
            Option(6, "Não tenho tempo disponível"),
            Option(7, "Bolsa ou auxílio insuficiente/inexistente"),
            Option(8, "Horários dos cursos oferecidos"),
            Option(9, "Uso problemático de álcool e/ou drogas"),
            Option(10, "Outra dificuldade", outro_texto=True),
            Option(11, "Não tenho interesse e/ou não tenho dificuldade"),
        ],
    ))

    Q.append(Question(
        id="q25_atividade_artistica",
        texto="25. Você faz alguma atividade artística, cultural e/ou esportiva?",
        tipo="single",
        opcoes=[Option(1, "Sim", outro_texto=True), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q26_beneficios",
        texto="26. Você recebe algum desses benefícios?",
        tipo="grid_sim_nao", instrucao_entrevistador="LER AS OPÇÕES",
        colunas=_SIM_NAO,
        linhas=[
            GridRow(1, "Pensão/Aposentadoria"),
            GridRow(2, "Seguro desemprego"),
            GridRow(3, "Bolsa Família"),
            GridRow(4, "Estadia Solidária (Enchente)"),
            GridRow(5, "Aluguel Social"),
            GridRow(6, "Aluguel Eventual"),
            GridRow(7, "Benefício de Prestação Continuada (LOAS)"),
            GridRow(8, "Auxílio moradia"),
            GridRow(9, "Vale transporte"),
            GridRow(10, "Outro benefício", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q27_celular",
        texto="27. Você usa celular, para:",
        tipo="multi",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR TODAS AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Redes sociais (WhatsApp, Instagram etc.)"),
            Option(2, "E-mail"),
            Option(3, "Ter documentos digitais"),
            Option(4, "Aplicativo de conta bancária/PIX"),
            Option(5, "Fazer pesquisa na internet"),
            Option(6, "Outro uso", outro_texto=True),
            Option(7, "Não tem celular"),
        ],
    ))

    # Q28-33 — filhos (skip se q28 == 0)
    Q.append(Question(
        id="q28_num_filhos", texto="28. Quantos filhos você tem?",
        tipo="digits",
        skip_to={"0": "q34_companheiro"},  # 0 pula para q34
    ))
    Q.append(Question(
        id="q29_filho_na_rua", texto="29. Algum deles nasceu depois que estava na rua?",
        tipo="single", condicional="q28_num_filhos > 0",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))
    Q.append(Question(
        id="q30_filho_retirado",
        texto="30. Já teve filho retirado e/ou perdeu o poder familiar (guarda) pela situação de rua?",
        tipo="single", condicional="q28_num_filhos > 0",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))
    Q.append(Question(
        id="q31_com_quem_filhos",
        texto="31. Com quem ficam os seus filhos com menos de 18 anos?",
        tipo="single", condicional="q28_num_filhos > 0",
        instrucao_entrevistador="NÃO LER AS OPÇÕES", nao_se_aplica=True,
        opcoes=[
            Option(1, "Comigo"),
            Option(2, "Com a mãe (se o entrevistado for o pai)"),
            Option(3, "Com o pai (se a entrevistada for a mãe)"),
            Option(4, "Com os avós da criança"),
            Option(5, "Com outro parente"),
            Option(6, "Com amiga/conhecida/vizinhos"),
            Option(7, "Teve filho recolhido"),
            Option(8, "Foi adotado"),
            Option(9, "Sozinhos"),
            Option(10, "Não sabe"),
            Option(11, "Outro", outro_texto=True),
        ],
    ))
    Q.append(Question(
        id="q32_filhos_ajudam", texto="32. Os seus filhos ajudam na sua sobrevivência?",
        tipo="single", condicional="q28_num_filhos > 0",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))
    Q.append(Question(
        id="q33_ajuda_filhos", texto="33. Você ajuda no sustento dos seus filhos?",
        tipo="single", condicional="q28_num_filhos > 0",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q34_companheiro",
        texto="34. Tem ou teve companheiro(a) fixo(a)?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Tem atualmente"),
            Option(2, "Já teve no passado"),
            Option(3, "Nunca teve"),
        ],
    ))

    Q.append(Question(
        id="q35_preferencia_sexo",
        texto="35. Qual a sua preferência em relação a sexo?", tipo="single",
        instrucao_entrevistador="LER AS OPÇÕES",
        opcoes=[
            Option(1, "Só com homens"),
            Option(2, "Só com mulheres"),
            Option(3, "Com homens e/ou com mulheres"),
            Option(4, "Outro", outro_texto=True),
            Option(5, "Prefiro não responder"),
        ],
    ))

    # Q36-38 — somente mulheres cis (genero == 3)
    Q.append(Question(
        id="q36_saude_feminina",
        texto="36. Com relação à saúde feminina, você costuma acessar/acessou gratuitamente:",
        tipo="multi", condicional="genero == 3",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR TODAS AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Absorventes"),
            Option(2, "Remédio para cólicas"),
            Option(3, "Consultas com ginecologista"),
            Option(4, "Exames ginecológicos (Mama e preventivo de câncer)"),
            Option(5, "Métodos contraceptivos"),
            Option(6, "Não acessa"),
        ],
    ))
    Q.append(Question(
        id="q37_gravida_rua", texto="37. Você já esteve grávida em situação de rua?",
        tipo="single", condicional="genero == 3",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))
    Q.append(Question(
        id="q38_prenatal", texto="38. Se sim, fez pré-natal?", tipo="single",
        condicional="genero == 3",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q39_preservativo",
        texto="39. Nas suas relações sexuais você utiliza preservativo?", tipo="single",
        nao_se_aplica=True,
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q40_contracepcao",
        texto="40. Nas suas relações sexuais você tem algum cuidado para não ter filhos?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES", nao_se_aplica=True,
        opcoes=[
            Option(1, "Sim, só preservativo (camisinha/preservativo feminino)"),
            Option(2, "Sim, pílula"),
            Option(3, "Sim, DIU, implante hormonal ou injeção"),
            Option(4, "Sim, coito interrompido"),
            Option(5, "Sim, laqueadura/ligação das trompas"),
            Option(6, "Sim, vasectomia"),
            Option(7, "Sim, outro", outro_texto=True),
            Option(8, "Não toma cuidado"),
        ],
    ))

    Q.append(Question(
        id="q41_familiar_rua", texto="41. Você tem algum familiar/parente que vive na rua?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q42_visita_familia",
        texto="42. Você vê e/ou visita familiares com que frequência?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Todos os dias"),
            Option(2, "1 a 2 vezes por semana"),
            Option(3, "1 a 2 vezes por mês"),
            Option(4, "1 a 2 vezes por ano"),
            Option(5, "1 a 2 vezes a cada 5 anos"),
            Option(6, "1 a 2 vezes a cada 10 anos"),
            Option(7, "Nunca"),
            Option(8, "Outra", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q43_dificuldade_familia",
        texto="43. Quais as maiores dificuldades de visitar/encontrar a família?",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "A família mora muito longe de POA"),
            Option(2, "Não tem dinheiro para transporte"),
            Option(3, "Alcoolismo na família/Uso de outras drogas"),
            Option(4, "Condições desfavoráveis da moradia"),
            Option(5, "Porque está jurado (ameaçado de morte)"),
            Option(6, "Não sabe onde está sua família"),
            Option(7, "Não quer visitar os familiares"),
            Option(8, "Não tem uma boa relação com a família"),
            Option(9, "Perdeu contato com a família"),
            Option(10, "Sente-se envergonhado pela sua situação"),
            Option(11, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q44_substancias",
        texto="44. Substâncias que usa ou consome e com que frequência:",
        tipo="grid_freq",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X AQUELAS QUE UTILIZA",
        colunas=_FREQ_COLS,
        linhas=[
            GridRow(1, "Lolô (benzina, gasolina, solvente, cola de sapateiro)"),
            GridRow(2, "Maconha (verde, pau podre, beck, baseado)"),
            GridRow(3, "Bebida alcoólica (cachaça, cerveja, uísque)"),
            GridRow(4, "Crack (pedra, brita, diaba)"),
            GridRow(5, "OX/Merla"),
            GridRow(6, "Cocaína (pó)"),
            GridRow(7, "Cigarro"),
            GridRow(8, "Heroína"),
            GridRow(9, "Ecstasy"),
            GridRow(10, "Spice (K2, Maconha sintética, Droga Zumbi)"),
            GridRow(11, "Álcool medicinal/Álcool de posto"),
            GridRow(12, "Outra", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q45_saude",
        texto="45. Condições ou problemas de saúde — tem ou faz tratamento:",
        tipo="grid_tem_tratamento",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X SE TEM OU FAZ TRATAMENTO",
        colunas=[GridColumn("tem", "Tem (Sim)"), GridColumn("trat", "Faz tratamento")],
        linhas=[
            GridRow(1, "Doenças de pele"),
            GridRow(2, "IST (Infecção Sexualmente Transmissível)"),
            GridRow(3, "HIV/AIDS"),
            GridRow(4, "Doença ou transtorno mental (nervos, ataque, convulsão, crise, depressão)"),
            GridRow(5, "Dependência química ou de álcool"),
            GridRow(6, "Doenças respiratórias/Asma"),
            GridRow(7, "Tuberculose"),
            GridRow(8, "Diabetes"),
            GridRow(9, "Hepatite"),
            GridRow(10, "Doença cardíaca (Sofre do coração)"),
            GridRow(11, "Dores no corpo"),
            GridRow(12, "Pressão alta"),
            GridRow(13, "Nos dentes"),
            GridRow(14, "Deficiência Física"),
            GridRow(15, "Doença renal (Cálculo/Pedra)"),
            GridRow(16, "Problemas de visão (Fraco das vistas)"),
            GridRow(17, "Problemas de audição"),
            GridRow(18, "Varizes/Má circulação"),
            GridRow(19, "Neurodivergência (Autismo e/ou TDAH)"),
            GridRow(20, "Outra", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q46_tratamento_dependencia",
        texto="46. Durante a sua vida, você já fez algum tipo de tratamento para dependência química ou de álcool?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim, estou fazendo"),
            Option(2, "Sim, mas não terminei"),
            Option(3, "Sim, conclui o tratamento"),
            Option(4, "Nunca fiz"),
            Option(5, "Nunca usei álcool/drogas"),
        ],
    ))

    Q.append(Question(
        id="q47_quando_doente",
        texto="47. Quando fica doente, o que faz em primeiro lugar?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "Procura a Unidade Básica de Saúde (UBS/Postinho)"),
            Option(2, "Procura a Unidade de Pronto Atendimento (UPA)"),
            Option(3, "Procura o Hospital/Pronto Socorro"),
            Option(4, "Procura o Consultório na Rua"),
            Option(5, "Procura pessoas de referência (família, amigos etc.)"),
            Option(6, "Procura abrigos"),
            Option(7, "Procura albergues"),
            Option(8, "Procura o Centro POP"),
            Option(9, "Procura instituição religiosa"),
            Option(10, "Se automedica"),
            Option(11, "Usa remédios caseiros (chás, mel com limão, etc.)"),
            Option(12, "Não faz nada/espera passar"),
            Option(13, "Nunca ficou doente"),
            Option(14, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q48_saude_mental",
        texto="48. Em relação a sua saúde mental, você:",
        tipo="multi",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR TODAS AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Tem dificuldades para dormir"),
            Option(2, "Já teve momentos que se sentiu sem esperanças"),
            Option(3, "Sente que está em sofrimento psíquico"),
            Option(4, "Sente que está fazendo uso problemático de álcool e outras drogas"),
            Option(5, "Sente que não tem problemas em relação à saúde mental"),
            Option(6, "Já procurou atendimento para saúde mental", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q49_medicamentos",
        texto="49. Quais dos seguintes medicamentos está usando no momento?",
        tipo="grid_sim_nao",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR CADA RESPOSTA",
        colunas=_SIM_NAO,
        linhas=[
            GridRow(1, "Para o coração"),
            GridRow(2, "Para pressão alta"),
            GridRow(3, "Para HIV/AIDS"),
            GridRow(4, "Para IST (Infecção Sexualmente Transmissível)"),
            GridRow(5, "Para tuberculose"),
            GridRow(6, "Para doença ou transtorno mental (nervos, ataque, convulsão, crise, depressão)"),
            GridRow(7, "Para transição de gênero hormonal (Estrogênio/Testosterona e bloqueadores)"),
            GridRow(8, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q50_motivo_rua",
        texto="50. Qual o principal motivo pelo qual veio parar na rua? (Caiu na rua?)",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Perda da moradia"),
            Option(2, "Desemprego"),
            Option(3, "Problemas de saúde"),
            Option(4, "Separação/Decepção amorosa"),
            Option(5, "Uso de drogas/Alcoolismo (na família)"),
            Option(6, "Uso de drogas/Alcoolismo (da pessoa)"),
            Option(7, "Porque a família está envolvida com o tráfico"),
            Option(8, "Conflitos e/ou Maus tratos na família (violência)"),
            Option(9, "Sofre ameaças/jurado na comunidade"),
            Option(10, "Saída da FASE"),
            Option(11, "Saída do Sistema Penitenciário (Prisões)"),
            Option(12, "Saída de Hospitais Psiquiátricos"),
            Option(13, "Saída/Egresso de abrigo para crianças e adolescentes"),
            Option(14, "Rejeição da família pela orientação sexual/gênero"),
            Option(15, "Preferência/Opção própria"),
            Option(16, "Não tem família/Não se sente bem na família"),
            Option(17, "Por causa da morte de algum familiar"),
            Option(18, "Expulsão de casa"),
            Option(19, "Pelos impactos da enchente"),
            Option(20, "Pelos impactos da pandemia"),
            Option(21, "Dificuldades financeiras"),
            Option(22, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q51_passa_tempo", texto="51. Com quem passa a maior parte do tempo na rua?",
        tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "Companheiro(a)"),
            Option(2, "Companheiro(a)/Filhos"),
            Option(3, "Filhos"),
            Option(4, "Irmãos"),
            Option(5, "Pais"),
            Option(6, "Outros parentes (tios, avós, primos)"),
            Option(7, "Amigos"),
            Option(8, "Companheiros de rua"),
            Option(9, "Sozinho"),
            Option(10, "Com Deus"),
            Option(11, "Animal"),
            Option(12, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q52_menos_gosta",
        texto="52. O que menos gosta na rua?", tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "A vigilância de órgãos da segurança pública (Brigada Militar/Polícia Civil/Guarda Municipal/ROMU)"),
            Option(2, "A vigilância privada"),
            Option(3, "A discriminação por estar na rua"),
            Option(4, "Condições climáticas (Chuva, frio e calor)"),
            Option(5, "As brigas"),
            Option(6, "Os roubos"),
            Option(7, "Medo/Insegurança/Violência"),
            Option(8, "Falta de comida/Fome"),
            Option(9, "Falta de trabalho"),
            Option(10, "Falta de banheiro/Lugar para tomar banho"),
            Option(11, "Não ter endereço fixo"),
            Option(12, "Remoções e retirada de pertences"),
            Option(13, "Nada"),
            Option(14, "Outro", outro_texto=True),
        ],
    ))

    # Q53 — 6 pares Likert
    _likert_labels = [
        ("q53_1", "53.1", "Com desconfiança", "Sem desconfiança"),
        ("q53_2", "53.2", "Com preconceito", "Sem preconceito"),
        ("q53_3", "53.3", "Com indiferença", "Sem indiferença"),
        ("q53_4", "53.4", "Com medo", "Sem medo"),
        ("q53_5", "53.5", "Com respeito", "Sem respeito"),
        ("q53_6", "53.6", "Com solidariedade", "Sem solidariedade"),
    ]
    for qid, num, opt1, opt2 in _likert_labels:
        Q.append(Question(
            id=qid,
            texto=f"53. Como a população de Porto Alegre trata as pessoas que vivem nas ruas? ({num})",
            tipo="likert_pair",
            opcoes=[Option(1, opt1), Option(2, opt2)],
        ))

    Q.append(Question(
        id="q54_rating_instituicoes",
        texto="54. Em uma nota de ZERO (pior) a CINCO (melhor), como você avalia a sua experiência com:",
        tipo="grid_rating_0_5",
        instrucao_entrevistador="LER CADA PERGUNTA E MARCAR A NOTA",
        colunas=[GridColumn(i, str(i)) for i in range(0, 6)] + [GridColumn("nc", "Não conhece")],
        linhas=[
            GridRow(1, "Família"),
            GridRow(2, "Escola"),
            GridRow(3, "Sua instituição religiosa"),
            GridRow(4, "Outras pessoas que estão na rua"),
            GridRow(5, "Outros moradores de Porto Alegre"),
            GridRow(6, "Brigada Militar"),
            GridRow(7, "Polícia Civil"),
            GridRow(8, "Guarda Municipal"),
            GridRow(9, "ROMU (Ronda Ostensiva Municipal)"),
            GridRow(10, "Ministério Público"),
            GridRow(11, "Defensoria Pública"),
            GridRow(12, "Abrigos"),
            GridRow(13, "Albergues"),
            GridRow(14, "Centro POP"),
            GridRow(15, "CRAS/CREAS"),
            GridRow(16, "EPA (EMEF Porto Alegre)"),
            GridRow(17, "Restaurante popular (Bandejão)"),
            GridRow(18, "Consultório na Rua"),
            GridRow(19, "Equipes de abordagem social/Ação Rua"),
            GridRow(20, "Serviço de Convivência e Fortalecimento de Vínculos (Ilê Mulher)"),
            GridRow(21, "Auxílios (Aluguel social/Aluguel eventual/Auxílio moradia)"),
            GridRow(22, "Pensões/pousadas"),
            GridRow(23, "Postos de Saúde"),
            GridRow(24, "Pronto Socorro"),
            GridRow(25, "Hospital"),
            GridRow(26, "Hospital Psiquiátrico"),
        ],
    ))

    Q.append(Question(
        id="q55_violencias",
        texto="55. Você já sofreu algumas dessas situações/violências?",
        tipo="grid_violencia",
        instrucao_entrevistador="LER CADA OPÇÃO E MARCAR COM X",
        colunas=_VIOLENCIA_COLS,
        linhas=[
            GridRow(1, "Violência doméstica e familiar"),
            GridRow(2, "Violência sexual"),
            GridRow(3, "Agressão física"),
            GridRow(4, "Roubo com arma ou com violência"),
            GridRow(5, "Tentativa de homicídio ou feminicídio"),
            GridRow(6, "Homofobia"),
            GridRow(7, "Transfobia"),
            GridRow(8, "Racismo"),
            GridRow(9, "Violência policial"),
            GridRow(10, "Violência institucional (serviços públicos, hospitais etc.)"),
            GridRow(11, "Retirada de pertences"),
            GridRow(12, "Remoções (do lugar)"),
            GridRow(13, "Outra situação/violência", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q56_praticou",
        texto="56. Quem praticou mais vezes essa violência?",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Familiares"),
            Option(2, "Companheiro(a)"),
            Option(3, "Policiais civis"),
            Option(4, "Brigadianos"),
            Option(5, "Guarda Municipal"),
            Option(6, "ROMU (Ronda Ostensiva Municipal)"),
            Option(7, "Trabalhadores da limpeza urbana/Garis"),
            Option(8, "Funcionários dos serviços para população em situação de rua"),
            Option(9, "Segurança privada"),
            Option(10, "Moradores das casas e apartamentos"),
            Option(11, "Traficantes"),
            Option(12, "Outros grupos de rua"),
            Option(13, "Pessoas desconhecidas"),
            Option(14, "Outro", outro_texto=True),
            Option(15, "Nunca sofri violência"),
        ],
    ))

    Q.append(Question(
        id="q57_medo",
        texto="57. Na rua tem medo principalmente de quê?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "Da polícia"),
            Option(2, "Ser agredido(a)"),
            Option(3, "Ser violentado(a) sexualmente"),
            Option(4, "Ser morto/assassinado(a)"),
            Option(5, "Dormir e não acordar no outro dia"),
            Option(6, "Ser roubado(a)/assaltado(a)"),
            Option(7, "Outro", outro_texto=True),
            Option(8, "Nada"),
        ],
    ))

    Q.append(Question(
        id="q58_abordado_policia",
        texto="58. Você já foi abordado ou detido pela polícia por estar em situação de rua?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim, uma vez"),
            Option(2, "Sim, mais de uma vez"),
            Option(3, "Nunca"),
        ],
    ))

    Q.append(Question(
        id="q59_barrado",
        texto="59. Você já foi impedido/barrado/expulso desses locais:",
        tipo="grid_sim_nao", instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X",
        colunas=_SIM_NAO,
        linhas=[
            GridRow(1, "Local de atendimento em rede de saúde"),
            GridRow(2, "Transporte coletivo"),
            GridRow(3, "Shopping Center"),
            GridRow(4, "Estabelecimentos comerciais/Restaurantes"),
            GridRow(5, "Órgãos públicos (Correios, Prefeitura)"),
            GridRow(6, "Bancos"),
            GridRow(7, "Lugares públicos (Praças, Paradas de ônibus)"),
            GridRow(8, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q60_organizacoes",
        texto="60. Organizações que conhece e/ou participa:",
        tipo="grid_conhece_participa",
        instrucao_entrevistador="LER AS OPÇÕES",
        colunas=[GridColumn("conh", "Conhece"), GridColumn("part", "Participa")],
        linhas=[
            GridRow("a", "Jornal Boca de Rua"),
            GridRow("b", "MNPR (Movimento Nacional da População em Situação de Rua)/Coletivo PopRua"),
            GridRow("c", "Amada Massa"),
            GridRow("d", "Pastoral do Povo da Rua"),
            GridRow("e", "CIAMP-RUA (Comitê Intersetorial de Acompanhamento e Monitoramento da Política Nacional para a População em Situação de Rua)"),
            GridRow("f", "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q61_votou", texto="61. Votou na última eleição (2024)?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        skip_to={"1": "q62_pandemia"},
        opcoes=[
            Option(1, "Sim"),
            Option(2, "Não"),
            Option(3, "Não lembra"),
        ],
    ))
    Q.append(Question(
        id="q61a_nao_votou", texto="61a. Se não votou, por quê?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Não tinha os documentos"),
            Option(2, "Impedimento legal/judicial"),
            Option(3, "Não quis votar"),
        ],
    ))

    Q.append(Question(
        id="q62_pandemia",
        texto="62. Você estava ou passou a viver em situação de rua durante a pandemia da COVID-19 (2020/2023)?",
        tipo="single",
        skip_to={"2": "q64_teve_covid"},
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))
    Q.append(Question(
        id="q63_pandemia_efeitos",
        texto="63. Se sim, como a pandemia afetou a sua vida?", tipo="multi",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Dificuldades de receber doações/alimentação"),
            Option(2, "Restrição de circulação/abordagem policial mais intensa"),
            Option(3, "Adoecimento por Covid-19"),
            Option(4, "Piora da saúde mental"),
            Option(5, "Violência ou ameaça"),
            Option(6, "Dificuldade e/ou negação de atendimento de saúde"),
            Option(7, "Perda dos vínculos com amigos e/ou familiares"),
            Option(8, "Não consegui acessar os locais para higiene pessoal"),
            Option(9, "Não tive como trabalhar ou ganhar dinheiro"),
            Option(10, "Não afetou"),
            Option(11, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q64_teve_covid", texto="64. Você teve COVID-19?", tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))
    Q.append(Question(
        id="q65_vacina_covid", texto="65. Você se vacinou contra a COVID-19?", tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    Q.append(Question(
        id="q66_enchente",
        texto="66. Você estava ou passou a viver em situação de rua quando ocorreu a enchente de maio de 2024 em Porto Alegre?",
        tipo="single",
        skip_to={"2": "q68_beneficio_enchente"},
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))
    Q.append(Question(
        id="q67_enchente_efeitos",
        texto="67. Se sim, como a enchente afetou a sua vida?", tipo="multi",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Perdi a casa e tive que vir para a rua"),
            Option(2, "Tive que ir para casa de parentes/amigos"),
            Option(3, "Fui para abrigo"),
            Option(4, "Me desloquei para outro território"),
            Option(5, "Fiquei sem ter como ganhar dinheiro"),
            Option(6, "Tive mais dificuldades de receber doações/alimentação"),
            Option(7, "Perdi meus pertences/animais"),
            Option(8, "Fiquei doente"),
            Option(9, "Perdi contato e/ou vínculos com amigos/familiares/comunidade"),
            Option(10, "Não consegui usar abrigos/serviços públicos por ser pessoa em situação de rua"),
            Option(11, "Não consegui receber os benefícios por ser pessoa em situação de rua"),
            Option(12, "Não afetou ou não foi atingido"),
            Option(13, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q68_beneficio_enchente", texto="68. Recebeu algum benefício por conta da enchente?",
        tipo="single",
        opcoes=[Option(1, "Sim", outro_texto=True), Option(2, "Não recebi")],
    ))
    Q.append(Question(
        id="q69_porque_nao_beneficio", texto="69. Se não, por quê?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Não sabia do benefício"),
            Option(2, "Não tinha os documentos"),
            Option(3, "Dificuldades de acesso (Internet/Sistema/Serviços)"),
            Option(4, "Outro", outro_texto=True),
        ],
    ))

    Q.append(Question(
        id="q70_vida_ultimo_ano",
        texto="70. Baseado na sua experiência com os serviços/políticas para população em situação de rua, você diria que a vida na rua no último ano:",
        tipo="single", instrucao_entrevistador="LER AS OPÇÕES",
        opcoes=[
            Option(1, "Melhorou"),
            Option(2, "Segue igual"),
            Option(3, "Piorou"),
        ],
    ))

    Q.append(Question(
        id="q71_algo_mais", texto="71. Tem mais alguma coisa que você gostaria de falar?",
        tipo="textarea",
    ))

    Q.append(Question(
        id="q72_status_final", texto="72. O entrevistado:", tipo="single",
        opcoes=[
            Option(1, "Respondeu a entrevista"),
            Option(2, "Não respondeu a entrevista, pois estava desorientado (álcool, drogas, saúde mental)"),
            Option(3, "Não respondeu a entrevista, pois apresentava comportamento agressivo e/ou hostil ao entrevistador"),
            Option(4, "Negou-se a responder a entrevista"),
            Option(5, "Não completou a entrevista"),
        ],
    ))

    Q.append(Question(
        id="q73_intercorrencias",
        texto="73. Caso tenha havido alguma intercorrência (interrupções, presença de outras pessoas, discussões e/ou dificuldades do entrevistado), utilize esse espaço para expor:",
        tipo="textarea",
    ))

    return Q


def _secao_questionario() -> Section:
    return Section(
        id="questionario",
        titulo="Questionário Amostral dos Adultos",
        descricao="COMEÇAR O QUESTIONÁRIO AMOSTRAL A PARTIR DAQUI",
        questoes=_questoes(),
    )


FORM_QUEST_ADULTOS = Form(
    tipo="03",
    codigo_instrumento=3,
    titulo="Questionário Amostral dos Adultos",
    secoes=ficha_adultos_sections() + [_secao_questionario()],
)

"""Instrumento 04 — Questionário Amostral dos Adolescentes (10 páginas, 58 questões).

Estrutura: ficha cadastral crianças (cabeçalho + I–VII) + 58 questões.
Regra especial: SE O ENTREVISTADO MARCAR SOMENTE AS ALTERNATIVAS SUBLINHADAS DAS
QUESTÕES V e VI, NÃO PROSSIGA PARA O QUESTIONÁRIO — validada no frontend através da
flag `is_sublinhado` das Option de V e VI.
"""
from app.forms._comum import ficha_criancas_sections
from app.forms.schema_types import Form, GridColumn, GridRow, Option, Question, Section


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


def _questoes() -> list[Question]:
    q: list[Question] = []

    # 1 Naturalidade
    q.append(Question(
        id="q1_naturalidade", texto="Onde nasceu?", tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "POA"),
            Option(2, "Região Metropolitana"),
            Option(3, "Interior do estado"),
            Option(4, "Outro estado", outro_texto=True),
            Option(5, "Outro país", outro_texto=True),
        ],
        obrigatoria=True,
    ))

    # 2 Tempo POA (composto)
    q.append(Question(
        id="q2_tempo_poa", texto="Há quanto tempo você vive em Porto Alegre?",
        tipo="tempo_composto",
        subcampos=[
            {"id": "anos", "label": "em anos", "tipo": "digits"},
            {"id": "meses", "label": "meses", "tipo": "digits"},
        ],
    ))

    # 2a Onde morava antes
    q.append(Question(
        id="q2a_onde_morava", texto="Onde morava antes de vir a Porto Alegre?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        nao_se_aplica=True,
        opcoes=[
            Option(1, "Região Metropolitana"),
            Option(2, "Interior do estado"),
            Option(3, "Outro estado", outro_texto=True),
            Option(4, "Outro país", outro_texto=True),
        ],
    ))

    # 3 Grid docs
    q.append(Question(
        id="q3_documentos",
        texto="Vou listar alguns documentos, me diga, por favor, quais você tem ou já fez:",
        tipo="grid_sim_nao",
        instrucao_entrevistador="LER AS OPÇÕES",
        linhas=[
            GridRow("cin", "Carteira de Identidade Nacional (CIN)"),
            GridRow("cpf", "CPF"),
            GridRow("ctps", "Carteira de Trabalho"),
            GridRow("titulo", "Título de Eleitor"),
            GridRow("nasc", "Certidão de Nascimento"),
            GridRow("casamento", "Certidão de Casamento ou de União Estável"),
            GridRow("sus", "Cartão SUS"),
            GridRow("cadunico", "Cadastro Único (NIS)"),
        ],
        colunas=_SIM_NAO,
    ))

    # 4 Última série concluída
    q.append(Question(
        id="q4_ultima_serie", texto="Qual foi a última série que você concluiu na escola?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "1º Ano do Ensino Fundamental"),
            Option(2, "2º Ano do Ensino Fundamental"),
            Option(3, "3º Ano do Ensino Fundamental"),
            Option(4, "4º Ano do Ensino Fundamental"),
            Option(5, "5º Ano do Ensino Fundamental"),
            Option(6, "6º Ano do Ensino Fundamental"),
            Option(7, "7º Ano do Ensino Fundamental"),
            Option(8, "8º Ano do Ensino Fundamental"),
            Option(9, "9º Ano do Ensino Fundamental"),
            Option(10, "1º Ano do Ensino Médio"),
            Option(11, "2º Ano do Ensino Médio"),
            Option(12, "3º Ano do Ensino Médio"),
            Option(13, "Primeiros Semestres da Faculdade/Universidade"),
            Option(14, "Nunca Estudei"),
            Option(15, "Não lembro/Não Sei"),
        ],
    ))

    # 5 Atividade artística
    q.append(Question(
        id="q5_atividade_artistica",
        texto="Você faz alguma atividade artística, cultural e/ou esportiva?",
        tipo="single",
        opcoes=[
            Option(1, "Sim", outro_texto=True),
            Option(2, "Não"),
        ],
    ))

    # 6 Religião
    q.append(Question(
        id="q6_religiao", texto="Tem alguma religião? Qual?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "Católica apostólica romana"),
            Option(2, "Evangélicas/Pentecostais"),
            Option(3, "Espírita"),
            Option(4, "Matriz africana (Candomblé/Umbanda/Batuque/Nação)"),
            Option(5, "Judaica"),
            Option(6, "Religiões orientais"),
            Option(7, "Outra", outro_texto=True),
            Option(8, "Não tem religião"),
        ],
    ))

    # 7 Tempo rua
    q.append(Question(
        id="q7_tempo_rua", texto="Há quanto tempo você vive na rua?",
        tipo="tempo_composto", nao_se_aplica=True,
        subcampos=[
            {"id": "anos", "label": "em ano(s)", "tipo": "digits"},
            {"id": "meses", "label": "mês(es)", "tipo": "digits"},
            {"id": "semanas", "label": "semana(s)", "tipo": "digits"},
        ],
    ))

    # 8 Local acordado (rank 1o/2o, 17 linhas)
    q.append(Question(
        id="q8_local_acordado",
        texto="Em que tipo de lugar você passa mais tempo quando está acordado?",
        tipo="grid_rank_1_2",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR O 1º E 2º LUGARES",
        linhas=[
            GridRow("1", "Praças/Parques"),
            GridRow("2", "Pontes/Viadutos"),
            GridRow("3", "Beira do rio"),
            GridRow("4", "Sinaleira"),
            GridRow("5", "Estacionamento"),
            GridRow("6", "Rodoviária"),
            GridRow("7", "Terminal de ônibus"),
            GridRow("8", "Calçadas/Marquises/Abas"),
            GridRow("9", "Em frente a comércio (Supermercados/Lojas/Restaurantes)"),
            GridRow("10", "Pelas ruas/perambulando/trabalhando"),
            GridRow("11", "Rede de Atendimento (CRAS/CREAS)"),
            GridRow("12", "Tele-centros/Lan House"),
            GridRow("13", "CAPSi"),
            GridRow("14", "Escola (EPA/EMEF Porto Alegre/Outras escolas)"),
            GridRow("15", "Serviço de Convivência e Fortalecimento de Vínculos"),
            GridRow("16", "Ocupações"),
            GridRow("17", "Outro local", outro_texto=True),
        ],
    ))

    # 9 Com quem passa tempo (multi até 3)
    q.append(Question(
        id="q9_com_quem_passa_tempo",
        texto="Com quem você passa a maior parte do tempo na rua?",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Companheiro(a)"),
            Option(2, "Filhos"),
            Option(3, "Irmãos"),
            Option(4, "Pais"),
            Option(5, "Outros parentes (tios, avós, primos)"),
            Option(6, "Companheiros de rua/amigos"),
            Option(7, "Sozinho"),
            Option(8, "Com Deus"),
            Option(9, "Animal de estimação"),
            Option(10, "Outro", outro_texto=True),
        ],
    ))

    # 10 O que faz na rua
    q.append(Question(
        id="q10_o_que_faz_na_rua",
        texto="Quando está na rua, o que você faz?",
        tipo="multi",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Trabalho"),
            Option(2, "Peço dinheiro"),
            Option(3, "Passo o dia (perambulando ou fazendo nada)"),
            Option(4, "Brinco"),
            Option(5, "Durmo"),
            Option(6, "Outro", outro_texto=True),
        ],
    ))

    # 11 Refeição principal (rank 1o/2o)
    q.append(Question(
        id="q11_refeicao",
        texto="Onde você faz a refeição mais importante do dia?",
        tipo="grid_rank_1_2",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR 1º E 2º LUGAR",
        linhas=[
            GridRow("1", "Igreja/Instituição Religiosa"),
            GridRow("2", "Abrigo"),
            GridRow("3", "Restaurante Popular (Bandejão)"),
            GridRow("4", "Compra com seu próprio dinheiro"),
            GridRow("5", "Na rua, quando ganha das pessoas"),
            GridRow("6", "Sopão da Getúlio ou marmitas e lanches distribuídos por entidades"),
            GridRow("7", "Centro POP"),
            GridRow("8", "Escola (EPA/EMEF Porto Alegre/Outras escolas)"),
            GridRow("9", "Na rua, em troca de trabalho"),
            GridRow("10", "Doação de restaurantes/bares"),
            GridRow("11", "Macaquinho (Sacola pendurada com comida)"),
            GridRow("12", "Cozinha Solidária/Comunitária"),
            GridRow("13", "Na minha ou casa de parentes/amigos"),
            GridRow("14", "Conselho Tutelar"),
            GridRow("15", "Serviço de Convivência e Fortalecimento de Vínculos"),
            GridRow("16", "Outro local", outro_texto=True),
        ],
    ))

    # 12 Higiene (multi até 3)
    q.append(Question(
        id="q12_higiene",
        texto="Onde normalmente realiza a sua higiene pessoal (lavar-se/tomar banho) e faz xixi e cocô?",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Banheiro público"),
            Option(2, "Rio/córregos/arroios"),
            Option(3, "Lugares públicos (ruas, praças, calçadas)"),
            Option(4, "Casa (onde moro) ou de casa de parentes/amigos"),
            Option(5, "Abrigos"),
            Option(6, "Centro POP"),
            Option(7, "Escola (EPA/EMEF Porto Alegre/Outras escolas)"),
            Option(8, "Estabelecimentos comerciais"),
            Option(9, "Banho solidário"),
            Option(10, "Conselho Tutelar"),
            Option(11, "Serviço de Convivência e Fortalecimento de Vínculos"),
            Option(12, "Outro", outro_texto=True),
        ],
    ))

    # 13 Serviços/Instituições (grid sim/não, 18 linhas)
    q.append(Question(
        id="q13_servicos",
        texto="Quais dessas instituições/serviços você costumar procurar/usar com frequência?",
        tipo="grid_sim_nao",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X",
        linhas=[
            GridRow("1", "Instituições religiosas"),
            GridRow("2", "Abrigos"),
            GridRow("3", "Centro POP"),
            GridRow("4", "Restaurante Popular (Bandejão)"),
            GridRow("5", "Consultório na Rua"),
            GridRow("6", "Unidade Básica de Saúde (UBS)"),
            GridRow("7", "Unidade de Pronto Atendimento (UPA)"),
            GridRow("8", "Ação Rua (SEAS, Serviço de Abordagem)"),
            GridRow("9", "Sopão da Getúlio"),
            GridRow("10", "Rede de Atendimento (CRAS/CREAS)"),
            GridRow("12", "Defensoria Pública"),
            GridRow("13", "Cozinha Solidária/Comunitárias"),
            GridRow("14", "Escola (EPA/EMEF Porto Alegre/Outras escolas)"),
            GridRow("15", "Conselho Tutelar"),
            GridRow("16", "Serviço de Convivência e Fortalecimento de Vínculos"),
            GridRow("17", "CAPSi"),
            GridRow("18", "Outro local", outro_texto=True),
        ],
        colunas=_SIM_NAO,
    ))

    # 14 Ocupação pai/mãe
    q.append(Question(
        id="q14_ocupacao_mae", texto="Qual é ou era a ocupação principal da tua Mãe?",
        tipo="text",
    ))
    q.append(Question(
        id="q14_ocupacao_pai", texto="Qual é ou era a ocupação principal do teu Pai?",
        tipo="text",
    ))

    # 15 Atividades faz/gostaria (grid 2 colunas)
    q.append(Question(
        id="q15_atividades",
        texto="Quais atividades você faz ou gostaria de fazer?",
        tipo="grid_faz_gostaria",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X AS ALTERNATIVAS DE CADA COLUNA",
        linhas=[
            GridRow("1", "Atividades esportivas coletivas (Futebol/Vôlei/Basquete)"),
            GridRow("2", "Atividades esportivas individuais (Ginástica/Natação/Atletismo/Lutas)"),
            GridRow("3", "Brincar"),
            GridRow("4", "Atividades culturais (Música/Teatro/Cinema)"),
            GridRow("5", "Curso de informática ou tecnologia"),
            GridRow("6", "Curso de línguas"),
            GridRow("7", "Cursos técnicos ou de capacitação (Manicure/Culinária/Artesanato/Atendimento ao Público)"),
            GridRow("8", "Não faz nada"),
            GridRow("9", "Outra", outro_texto=True),
        ],
        colunas=[GridColumn(1, "O que você faz"), GridColumn(2, "O que você gostaria de fazer")],
    ))

    # 16 Ganha dinheiro (skip to 24 se Não)
    q.append(Question(
        id="q16_ganha_dinheiro",
        texto="Faz alguma atividade para ganhar dinheiro na rua?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
        skip_to={"2": "q24_beneficios"},
    ))

    # 17 O que faz (rank 1o/2o, 11 linhas)
    q.append(Question(
        id="q17_atividade_renda",
        texto="O que você faz para ganhar dinheiro",
        tipo="grid_rank_1_2",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR A 1ª E 2ª ATIVIDADE",
        linhas=[
            GridRow("1", "Lava/guarda carros/flanelinha"),
            GridRow("2", "Carrega sacolas/caixas (supermercados e feiras)"),
            GridRow("3", "Carga e descarga/Montagem de eventos"),
            GridRow("4", "Vende coisas (jornais, doces, frutas, amendoim, panos de pratos e/ou flores)"),
            GridRow("5", "Coleta material reciclável"),
            GridRow("6", "Distribui panfletos"),
            GridRow("7", "Limpeza urbana/faxina"),
            GridRow("8", "Pede dinheiro"),
            GridRow("9", "Manutenção de jardins e pátios/Cortador de grama"),
            GridRow("10", "Faz arte/artesanato/música/dança/malabares"),
            GridRow("11", "Outra", outro_texto=True),
        ],
    ))

    # 18 Turnos
    q.append(Question(
        id="q18_turnos",
        texto="Você realiza essa atividade em quantos turnos?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Um turno por dia"),
            Option(2, "Dois turnos por dia"),
            Option(3, "Três turnos por dia"),
            Option(4, "Alguns turnos durante a semana"),
            Option(5, "Somente no final de semana"),
        ],
    ))

    # 19 Sai do bairro
    q.append(Question(
        id="q19_sai_bairro",
        texto="Você sai do seu bairro para realizar essa atividade?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    # 20 Renda composta
    q.append(Question(
        id="q20_renda",
        texto="Somando tudo o que ganha, incluindo benefícios, poderia me dizer qual a sua renda?",
        tipo="renda_composta",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E PREENCHER APENAS UMA DAS ALTERNATIVAS",
        subcampos=[
            {"id": "dia", "label": "Por dia (R$)", "tipo": "number_currency"},
            {"id": "semana", "label": "Por semana (R$)", "tipo": "number_currency"},
            {"id": "mes", "label": "Por mês (R$)", "tipo": "number_currency"},
        ],
    ))

    # 21 Destino dinheiro
    q.append(Question(
        id="q21_destino_dinheiro",
        texto="O dinheiro que você ganha:",
        tipo="single", instrucao_entrevistador="LER AS OPÇÕES",
        opcoes=[
            Option(1, "Fica todo com você"),
            Option(2, "Entrega tudo para a família"),
            Option(3, "Entrega parte para a família e fica com outra"),
            Option(4, "Divide com os amigos na rua"),
            Option(5, "Entrega parte para outro adulto (não da família)"),
            Option(6, "Entrega tudo para outro adulto (não da família)"),
            Option(7, "Entrega parte para a família e parte para outro adulto (não da família)"),
        ],
    ))

    # 22 Texto livre
    q.append(Question(
        id="q22_livre_dinheiro",
        texto="Se você fica com algum dinheiro, o que faz com ele?",
        tipo="textarea",
    ))

    # 23 Idade 1o trabalho
    q.append(Question(
        id="q23_idade_primeiro_trabalho",
        texto="Com quantos anos você começou a fazer alguma coisa para ganhar dinheiro?",
        tipo="digits",
    ))

    # 24 Benefícios (grid sim/não/não sei, 14 linhas)
    q.append(Question(
        id="q24_beneficios",
        texto="Você ou sua família participam de algum desses programas/benefícios?",
        tipo="grid_sim_nao_naosei",
        instrucao_entrevistador="LER AS OPÇÕES",
        linhas=[
            GridRow("1", "Pensão/Aposentadoria"),
            GridRow("2", "Seguro desemprego"),
            GridRow("3", "Bolsa Família"),
            GridRow("4", "Estadia Solidária (Enchente)"),
            GridRow("5", "Aluguel Social"),
            GridRow("6", "Aluguel Eventual"),
            GridRow("7", "Benefício de Prestação Continuada (LOAS)"),
            GridRow("8", "Auxílio moradia"),
            GridRow("9", "Pé de Meia"),
            GridRow("10", "Vale transporte"),
            GridRow("11", "ID Jovem"),
            GridRow("12", "Jovem Aprendiz"),
            GridRow("13", "Todo Jovem na Escola"),
            GridRow("14", "Outro benefício", outro_texto=True),
        ],
        colunas=_SIM_NAO_NAOSEI,
    ))

    # 25 Parente na rua
    q.append(Question(
        id="q25_parente_rua",
        texto="Alguém da sua família vive na rua?",
        tipo="single",
        opcoes=[
            Option(1, "Sim", outro_texto=True),  # "Quem?"
            Option(2, "Não"),
        ],
    ))

    # 26 Saúde (grid sim/faz tratamento, 20 linhas)
    q.append(Question(
        id="q26_saude",
        texto="Agora vou listar algumas condições ou problemas de saúde, me diga, por favor, se tem ou não:",
        tipo="grid_tem_tratamento",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X SE TEM OU FAZ TRATAMENTO",
        linhas=[
            GridRow("1", "Doenças de pele"),
            GridRow("2", "IST (Infecção Sexualmente Transmissível)"),
            GridRow("3", "HIV/AIDS"),
            GridRow("4", "Doença ou transtorno mental (nervos, ataque, convulsão, crise, depressão)"),
            GridRow("5", "Dependência química ou de álcool"),
            GridRow("6", "Doenças respiratórias/Asma"),
            GridRow("7", "Tuberculose"),
            GridRow("8", "Diabetes"),
            GridRow("9", "Hepatite"),
            GridRow("10", "Doença cardíaca (Sofre do coração)"),
            GridRow("11", "Dores no corpo"),
            GridRow("12", "Pressão alta"),
            GridRow("13", "Nos dentes"),
            GridRow("14", "Deficiência Física"),
            GridRow("15", "Doença renal (Cálculo/Pedra)"),
            GridRow("16", "Problemas de visão (Fraco das vistas)"),
            GridRow("17", "Problemas de audição"),
            GridRow("18", "Varizes/Má circulação"),
            GridRow("19", "Neurodivergência (Autismo e/ou TDAH)"),
            GridRow("20", "Outra", outro_texto=True),
        ],
        colunas=[GridColumn(1, "Sim"), GridColumn(2, "Faz tratamento")],
    ))

    # 27 Quando doente
    q.append(Question(
        id="q27_quando_doente",
        texto="Quando fica doente, o que faz em primeiro lugar?",
        tipo="single",
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR APENAS UMA ALTERNATIVA",
        opcoes=[
            Option(1, "Procura a UBS (Postinho)"),
            Option(2, "Procura a Unidade de Pronto Atendimento (UPA)"),
            Option(3, "Procura o Hospital/Pronto Socorro"),
            Option(4, "Procura o Consultório de Rua"),
            Option(5, "Procura pessoas de referência (família, amigos, etc.)"),
            Option(6, "Procura abrigos"),
            Option(7, "Procura o Centro POP"),
            Option(8, "Procura instituição religiosa"),
            Option(9, "Se automedica"),
            Option(10, "Usa remédios caseiros (chás, mel com limão etc.)"),
            Option(11, "Não faz nada/espera passar"),
            Option(12, "Nunca ficou doente"),
            Option(13, "Outro", outro_texto=True),
        ],
    ))

    # 28 Substâncias (grid freq, 12 linhas)
    q.append(Question(
        id="q28_substancias",
        texto="Agora vou listar algumas substâncias, me diga, por favor, se usa ou consome alguma delas e com que frequência:",
        tipo="grid_freq",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X A COLUNA CORRESPONDENTE",
        linhas=[
            GridRow("1", "Lolô (benzina, gasolina, solvente, cola de sapateiro)"),
            GridRow("2", "Maconha (verde, pau podre, beck, baseado)"),
            GridRow("3", "Bebida alcoólica (cachaça, cerveja, uísque)"),
            GridRow("4", "Crack (pedra, brita, diaba)"),
            GridRow("5", "OX/Merla"),
            GridRow("6", "Cocaína (pó)"),
            GridRow("7", "Cigarro"),
            GridRow("8", "Heroína"),
            GridRow("9", "Ectasy"),
            GridRow("10", "Spice (K2, Maconha sintética, Droga Zumbi)"),
            GridRow("11", "Álcool medicinal/Álcool de posto"),
            GridRow("12", "Outra", outro_texto=True),
        ],
        colunas=_FREQ_COLS,
    ))

    # 29 Tratamento
    q.append(Question(
        id="q29_tratamento",
        texto="Durante a sua vida, você já fez algum tipo de tratamento para parar/reduzir com o uso de álcool e/ou drogas?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim, estou fazendo"),
            Option(2, "Sim, mas não terminei"),
            Option(3, "Sim, conclui o tratamento"),
            Option(4, "Nunca fiz"),
            Option(5, "Nunca usei álcool/drogas"),
        ],
    ))

    # 30 Saúde mental (multi)
    q.append(Question(
        id="q30_saude_mental",
        texto="Em relação a sua saúde mental, você:",
        tipo="multi", instrucao_entrevistador="LER AS OPÇÕES E MARCAR TODAS AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Tem dificuldades para dormir"),
            Option(2, "Já teve momentos que se sentiu sem esperanças"),
            Option(3, "Sente que está em sofrimento psíquico"),
            Option(4, "Sente que está fazendo uso problemático de álcool e outras drogas"),
            Option(5, "Sente que não tem problemas em relação à saúde mental"),
            Option(6, "Já procurou atendimento para saúde mental. Se não procurou, por quê?", outro_texto=True),
        ],
    ))

    # 31 Se considera menino(a) de rua
    q.append(Question(
        id="q31_menino_de_rua",
        texto="Você se considera menino(a) de rua?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim. Por quê?", outro_texto=True),
            Option(2, "Não. Por quê?", outro_texto=True),
            Option(3, "Não sei responder"),
        ],
    ))

    # 32 O que menos gosta (multi até 3)
    q.append(Question(
        id="q32_menos_gosta",
        texto="O que menos gosta na rua?",
        tipo="multi_max", max_selecoes=3,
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
            Option(12, "Conselho Tutelar"),
            Option(13, "Serviço de Convivência e Fortalecimento de Vínculos"),
            Option(14, "Remoções e retirada de pertences"),
            Option(15, "Nada"),
            Option(16, "Outro", outro_texto=True),
        ],
    ))

    # 33 Motivo rua (multi até 3)
    q.append(Question(
        id="q33_motivo_rua",
        texto="Qual o principal motivo pelo qual veio parar na rua? (Caiu na rua?)",
        tipo="multi_max", max_selecoes=3,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR ATÉ TRÊS",
        opcoes=[
            Option(1, "Perda da moradia"),
            Option(2, "Problemas de saúde"),
            Option(3, "Separação/Decepção amorosa"),
            Option(4, "Uso de drogas/Alcoolismo (na família)"),
            Option(5, "Uso de drogas/Alcoolismo (da pessoa)"),
            Option(6, "Porque a família está envolvida com o tráfico"),
            Option(7, "Conflitos e/ou Maus tratos na família (violência)"),
            Option(8, "Sofre ameaças/jurado na comunidade"),
            Option(9, "Saída da FASE"),
            Option(10, "Saída de Hospitais Psiquiátricos"),
            Option(11, "Saída/Egresso de abrigo para crianças e adolescentes"),
            Option(12, "Rejeição da família pela orientação sexual/gênero"),
            Option(13, "Preferência/Opção própria"),
            Option(14, "Não tem família/Não se sente bem na família"),
            Option(15, "Por causa da morte de algum familiar"),
            Option(16, "Expulsão de casa"),
            Option(17, "Pelos impactos da enchente"),
            Option(18, "Pelos impactos da pandemia"),
            Option(19, "Dificuldades financeiras"),
            Option(20, "Outro", outro_texto=True),
        ],
    ))

    # 34.1 - 34.6 Likert pairs
    pares = [
        ("q34_1", "Com desconfiança", "Sem desconfiança"),
        ("q34_2", "Com preconceito", "Sem preconceito"),
        ("q34_3", "Com indiferença", "Sem indiferença"),
        ("q34_4", "Com medo", "Sem medo"),
        ("q34_5", "Com respeito", "Sem respeito"),
        ("q34_6", "Com solidariedade", "Sem solidariedade"),
    ]
    for qid, a, b in pares:
        q.append(Question(
            id=qid, texto=f"{a} / {b}", tipo="likert_pair",
            opcoes=[Option(1, a), Option(2, b)],
        ))

    # 35 Rating 0-5 + nc (30 instituições)
    instituicoes = [
        ("1", "Família"),
        ("2", "Escola"),
        ("3", "Sua instituição religiosa"),
        ("4", "Outras pessoas que estão na rua"),
        ("5", "Outros moradores de Porto Alegre"),
        ("6", "Brigada Militar"),
        ("7", "Polícia Civil"),
        ("8", "Guarda Municipal"),
        ("9", "ROMU (Ronda Ostensiva Municipal)"),
        ("10", "DECA (Departamento Estadual da Criança e do Adolescente)"),
        ("11", "Ministério Público"),
        ("12", "Defensoria Pública"),
        ("13", "Juizado da Infância e Juventude"),
        ("14", "Conselho Tutelar"),
        ("15", "Abrigos"),
        ("16", "Centro POP"),
        ("17", "CRAS/CREAS"),
        ("18", "Escola"),
        ("19", "EPA (EMEF Porto Alegre)"),
        ("20", "Restaurante popular (Bandejão)"),
        ("21", "Consultório na Rua"),
        ("22", "Equipes de abordagem social"),
        ("23", "Serviço de Convivência e Fortalecimento de Vínculos"),
        ("24", "Auxílios (Aluguel social/Aluguel eventual/Auxílio moradia)"),
        ("25", "Pensões/pousadas"),
        ("26", "Postos de Saúde"),
        ("27", "Pronto Socorro"),
        ("28", "Hospital"),
        ("29", "Hospital Psiquiátrico"),
        ("30", "CAPSi"),
    ]
    q.append(Question(
        id="q35_avaliacao_instituicoes",
        texto="Em uma nota de ZERO (pior) a CINCO (melhor), como você avalia a sua experiência com:",
        tipo="grid_rating_0_5",
        instrucao_entrevistador="LER CADA PERGUNTA E MARCAR A NOTA",
        linhas=[GridRow(k, v) for k, v in instituicoes],
        colunas=[GridColumn(i, str(i)) for i in range(0, 6)] + [GridColumn(99, "Não conhece")],
    ))

    # 36 Violências (grid 3 col, 14 linhas)
    q.append(Question(
        id="q36_violencias",
        texto="Você já sofreu algumas dessas situações/violências?",
        tipo="grid_violencia",
        instrucao_entrevistador="LER CADA OPÇÃO E MARCAR COM X",
        linhas=[
            GridRow("1", "Violência doméstica e familiar"),
            GridRow("2", "Violência sexual"),
            GridRow("3", "Agressão física fora do contexto familiar (na rua)"),
            GridRow("4", "Roubo com arma ou com violência"),
            GridRow("5", "Tentativa de homicídio ou feminicídio"),
            GridRow("6", "Homofobia"),
            GridRow("7", "Transfobia"),
            GridRow("8", "Racismo"),
            GridRow("9", "Bullying ou violência de colegas"),
            GridRow("10", "Violência policial"),
            GridRow("11", "Violência institucional (serviços públicos, hospitais etc.)"),
            GridRow("12", "Retirada de pertences"),
            GridRow("13", "Remoções (do lugar)"),
            GridRow("14", "Outra situação/violência", outro_texto=True),
        ],
        colunas=_VIOLENCIA_COLS,
    ))

    # 37 Quem praticou (multi até 3)
    q.append(Question(
        id="q37_quem_praticou",
        texto="Quem praticou mais vezes essa violência?",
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

    # 38 Medo
    q.append(Question(
        id="q38_medo",
        texto="Na rua tem medo principalmente de quê?",
        tipo="single",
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

    # 39 Polícia
    q.append(Question(
        id="q39_policia",
        texto="Você já foi abordado/detido(a) pela polícia por estar em situação de rua?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim, uma vez"),
            Option(2, "Sim, mais de uma vez"),
            Option(3, "Nunca"),
        ],
    ))

    # 40 Conselho Tutelar
    q.append(Question(
        id="q40_conselho_tutelar",
        texto="Você já foi abordado(a) ou procurou o conselho tutelar?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim, uma vez"),
            Option(2, "Sim, mais de uma vez"),
            Option(3, "Nunca"),
        ],
    ))

    # 41 Barrado (grid sim/não, 8 linhas)
    q.append(Question(
        id="q41_barrado",
        texto="Você já foi impedido/barrado/expulso desses locais:",
        tipo="grid_sim_nao",
        instrucao_entrevistador="LER AS OPÇÕES E MARCAR COM X",
        linhas=[
            GridRow("1", "Local de atendimento em rede de saúde"),
            GridRow("2", "Transporte coletivo"),
            GridRow("3", "Shopping Center"),
            GridRow("4", "Estabelecimentos comerciais/Restaurantes"),
            GridRow("5", "Órgãos públicos (Correios, Prefeitura)"),
            GridRow("6", "Bancos"),
            GridRow("7", "Lugares públicos (Praças, Paradas de ônibus)"),
            GridRow("8", "Outro", outro_texto=True),
        ],
        colunas=_SIM_NAO,
    ))

    # 42 Socioeducativa
    q.append(Question(
        id="q42_socioeducativa",
        texto="Você cumpre ou já cumpriu medida socioeducativa?",
        tipo="single", instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Sim, cumpro ou já cumpri medida de meio aberto (Prestação de Serviços à Comunidade/Liberdade Assistida)"),
            Option(2, "Sim, cumpro ou já cumpri medida de meio fechado (Internação ou Semiliberdade)"),
            Option(3, "Não"),
        ],
    ))

    # 43 Abrigado
    q.append(Question(
        id="q43_abrigado",
        texto="Você já esteve abrigado em medida de proteção especial?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    # 44 Filhos (skip to 48 se 0)
    q.append(Question(
        id="q44_num_filhos",
        texto="Quantos filhos você tem?",
        tipo="digits",
        skip_to={"0": "q48_preservativo"},
    ))

    # 45 Nasceu rua (skip to 47 se Não)
    q.append(Question(
        id="q45_filho_nasceu_rua",
        texto="Algum deles nasceu depois que estava na rua?",
        tipo="single",
        condicional="q44_num_filhos > 0",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
        skip_to={"2": "q47_onde_filhos"},
    ))

    # 46 Filho retirado
    q.append(Question(
        id="q46_filho_retirado",
        texto="Já teve filho retirado e/ou perdeu o poder familiar (guarda) pela situação de rua?",
        tipo="single",
        condicional="q44_num_filhos > 0",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    # 47 Onde ficam filhos
    q.append(Question(
        id="q47_onde_filhos",
        texto="Com quem ficam os seus filhos?",
        tipo="single",
        condicional="q44_num_filhos > 0",
        instrucao_entrevistador="NÃO LER AS OPÇÕES",
        opcoes=[
            Option(1, "Comigo"),
            Option(2, "Com a mãe (se o entrevistado for o pai)"),
            Option(3, "Com o pai (se a entrevistada for a mãe)"),
            Option(4, "Com os avós da criança"),
            Option(5, "Com outro parente"),
            Option(6, "Com amiga/conhecida/vizinhos"),
            Option(7, "Teve filho recolhido"),
            Option(8, "Foi adotado"),
            Option(9, "Não sabe"),
            Option(10, "Outro", outro_texto=True),
        ],
    ))

    # 48 Preservativo
    q.append(Question(
        id="q48_preservativo",
        texto="Nas suas relações sexuais você utiliza preservativo?",
        tipo="single", nao_se_aplica=True,
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    # 49 Cuidados contracepção (multi)
    q.append(Question(
        id="q49_contracepcao",
        texto="Nas suas relações sexuais você têm algum cuidado para não ter filhos?",
        tipo="multi", nao_se_aplica=True,
        instrucao_entrevistador="NÃO LER AS OPÇÕES E MARCAR AS ALTERNATIVAS INDICADAS",
        opcoes=[
            Option(1, "Sim, só preservativo (camisinha/preservativo feminino)"),
            Option(2, "Sim, pílula"),
            Option(3, "Sim, DIU, implante hormonal ou injeção"),
            Option(4, "Sim, coito interrompido"),
            Option(5, "Sim, laqueadura/ligação das trompas"),
            Option(6, "Sim, outro", outro_texto=True),
            Option(7, "Não toma cuidado"),
        ],
    ))

    # 50 Pandemia (skip to 52 se Não)
    q.append(Question(
        id="q50_pandemia",
        texto="Você estava ou passou a viver em situação de rua durante a pandemia da COVID-19 (2020/2023)?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
        skip_to={"2": "q52_teve_covid"},
    ))

    # 51 Pandemia efeitos
    q.append(Question(
        id="q51_pandemia_efeitos",
        texto="Se sim, como a pandemia afetou a sua vida?",
        tipo="multi", condicional="q50_pandemia == 1",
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
            Option(10, "Outro", outro_texto=True),
        ],
    ))

    # 52 Teve COVID
    q.append(Question(
        id="q52_teve_covid", texto="Você teve COVID-19?", tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    # 53 Vacinou
    q.append(Question(
        id="q53_vacinou_covid", texto="Você se vacinou contra a COVID-19?", tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
    ))

    # 54 Enchente (skip to 56 se Não)
    q.append(Question(
        id="q54_enchente",
        texto="Você estava ou passou a viver em situação de rua quando ocorreu a enchente de maio de 2024 em Porto Alegre?",
        tipo="single",
        opcoes=[Option(1, "Sim"), Option(2, "Não")],
        skip_to={"2": "q56_texto_livre"},
    ))

    # 55 Enchente efeitos
    q.append(Question(
        id="q55_enchente_efeitos",
        texto="Se sim, como a enchente afetou a sua vida?",
        tipo="multi", condicional="q54_enchente == 1",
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

    # 56 Texto livre
    q.append(Question(
        id="q56_texto_livre",
        texto="Tem mais alguma coisa que você gostaria de falar?",
        tipo="textarea",
    ))

    # 57 Status final entrevista
    q.append(Question(
        id="q57_status_final", texto="O entrevistado:", tipo="single",
        opcoes=[
            Option(1, "Respondeu a entrevista"),
            Option(2, "Não respondeu a entrevista, pois estava desorientado (álcool, drogas, saúde mental)"),
            Option(3, "Não respondeu a entrevista, pois apresentava comportamento agressivo e/ou hostil ao entrevistador"),
            Option(4, "Negou-se a responder a entrevista"),
            Option(5, "Não completou a entrevista"),
        ],
    ))

    # 58 Intercorrências
    q.append(Question(
        id="q58_intercorrencias",
        texto="Caso tenha havido alguma intercorrência (interrupções, presença de outras pessoas, discussões e/ou dificuldades do entrevistado), utilize esse espaço para expor:",
        tipo="textarea",
    ))

    return q


def _secao_questionario() -> Section:
    return Section(
        id="questionario",
        titulo="Questionário Amostral dos Adolescentes",
        descricao=(
            "COMEÇAR O QUESTIONÁRIO AMOSTRAL A PARTIR DAQUI. "
            "SE O ENTREVISTADO MARCAR SOMENTE AS ALTERNATIVAS SUBLINHADAS DAS QUESTÕES V e VI, "
            "NÃO PROSSIGA PARA O QUESTIONÁRIO."
        ),
        questoes=_questoes(),
    )


FORM_QUEST_ADOLESCENTES = Form(
    tipo="04",
    codigo_instrumento=4,
    titulo="Questionário Amostral dos Adolescentes",
    secoes=ficha_criancas_sections() + [_secao_questionario()],
)

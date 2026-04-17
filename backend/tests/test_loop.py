"""Testes do loop completo: schema, numeração, CRUD e export CSV."""
import io
import csv


def _ficha_adultos_payload(**over):
    base = {
        "data_entrevista": "2026-04-15",
        "entrevistador": "Ana Silva",
        "supervisor": "Carlos",
        "facilitador": "Maria",
        "informante": 1,
        "dia_semana": 3,
        "turno": 2,
        "status_entrevistado": 1,
        "bairro": "Centro",
        "regiao_op": "Centro",
        "rua_ref": "Av. Borges de Medeiros",
        "numero_local": 1500,
        "nome": "João Exemplo",
        "apelido": "Jão",
        "data_nascimento": "1980-05-10",
        "idade": 45,
        "nome_mae": "Maria Exemplo",
        "cor_raca": 3,
        "genero": 1,
    }
    base.update(over)
    return base


def test_schema_endpoint(client):
    r = client.get("/api/forms/01/schema")
    assert r.status_code == 200
    data = r.json()
    assert data["tipo"] == "01"
    assert data["codigo_instrumento"] == 1
    assert data["titulo"] == "Ficha Cadastral dos Adultos"
    secoes = {s["id"] for s in data["secoes"]}
    assert secoes == {"cabecalho", "I", "II", "III", "IV"}


def test_preview_numero_inicial(client):
    r = client.get("/api/submissions/preview-numero")
    assert r.status_code == 200
    assert r.json() == {"proximo_numero": 1}


def test_criar_submission_numera_global(client):
    r1 = client.post("/api/submissions", json={
        "tipo_instrumento": "01",
        "payload": _ficha_adultos_payload(),
    })
    assert r1.status_code == 201, r1.text
    assert r1.json()["numero"] == 1
    assert r1.json()["tipo_instrumento"] == "01"

    r2 = client.post("/api/submissions", json={
        "tipo_instrumento": "01",
        "payload": _ficha_adultos_payload(nome="Segundo"),
    })
    assert r2.status_code == 201
    assert r2.json()["numero"] == 2

    # Preview deve acompanhar
    r = client.get("/api/submissions/preview-numero")
    assert r.json() == {"proximo_numero": 3}


def test_validacao_obrigatorios(client):
    r = client.post("/api/submissions", json={
        "tipo_instrumento": "01",
        "payload": {"nome": "Sem campos suficientes"},
    })
    assert r.status_code == 422
    erros = {e["campo"] for e in r.json()["detail"]["erros"]}
    assert "data_entrevista" in erros
    assert "cor_raca" in erros
    assert "genero" in erros


def test_validacao_opcao_invalida(client):
    payload = _ficha_adultos_payload(cor_raca=99)  # 99 não é opção em cor_raca
    r = client.post("/api/submissions", json={
        "tipo_instrumento": "01",
        "payload": payload,
    })
    assert r.status_code == 422
    erros = {e["campo"] for e in r.json()["detail"]["erros"]}
    assert "cor_raca" in erros


def test_listar_e_ler_submission(client):
    r1 = client.post("/api/submissions", json={
        "tipo_instrumento": "01",
        "payload": _ficha_adultos_payload(),
    })
    sid = r1.json()["id"]

    r2 = client.get("/api/submissions")
    assert r2.status_code == 200
    assert len(r2.json()) == 1

    r3 = client.get(f"/api/submissions/{sid}")
    assert r3.status_code == 200
    body = r3.json()
    assert body["numero"] == 1
    assert body["payload"]["cor_raca"] == 3
    assert body["entrevistador"] == "Ana Silva"


def test_export_csv(client):
    for i in range(3):
        client.post("/api/submissions", json={
            "tipo_instrumento": "01",
            "payload": _ficha_adultos_payload(nome=f"Pessoa {i}"),
        })
    r = client.get("/api/export/01.csv")
    assert r.status_code == 200
    # remove BOM
    text = r.text.lstrip("\ufeff")
    reader = csv.DictReader(io.StringIO(text))
    rows = list(reader)
    assert len(rows) == 3
    assert rows[0]["numero"] == "1"
    assert rows[0]["cor_raca"] == "3"
    assert rows[0]["entrevistador"] == "Ana Silva"
    # Opções do informante (valor=5 é "Outro") devem existir apenas para multi/grid
    # Como informante é single, só deve haver coluna única "informante"
    assert "informante" in reader.fieldnames
    assert "informante__opt_1" not in reader.fieldnames


def test_dashboard_stats(client):
    for cor in (1, 1, 3, 3, 5):
        client.post("/api/submissions", json={
            "tipo_instrumento": "01",
            "payload": _ficha_adultos_payload(cor_raca=cor),
        })
    r = client.get("/api/dashboard/stats")
    assert r.status_code == 200
    stats = r.json()
    assert stats["total"] == 5
    assert stats["por_instrumento"]["01"] == 5
    assert stats["cor_raca"]["1"] == 2
    assert stats["cor_raca"]["3"] == 2
    assert stats["cor_raca"]["5"] == 1


def test_settings_roundtrip(client):
    r = client.get("/api/settings")
    assert r.status_code == 200
    assert r.json()["anthropic_api_key_set"] is False

    r = client.put("/api/settings", json={"anthropic_api_key": "sk-test-xxx", "vision_model": "claude-opus-4-6"})
    assert r.status_code == 200
    body = r.json()
    assert body["anthropic_api_key_set"] is True
    assert body["vision_model"] == "claude-opus-4-6"

"""Fixtures de teste.

Estratégia: um banco SQLite em arquivo temporário compartilhado pela sessão
de testes; entre cada teste, apaga-se todo o conteúdo das tabelas e
reinicia-se o contador global.
"""
import os
import tempfile
import sys

import pytest


# Executado ANTES de qualquer import de app.* — garante config correta
_TMP_DIR = tempfile.mkdtemp(prefix="caminhos_test_")
os.environ["CAMINHOS_DB_PATH"] = os.path.join(_TMP_DIR, "test.db")
os.environ["CAMINHOS_SCANS_DIR"] = os.path.join(_TMP_DIR, "scans")
os.environ["CAMINHOS_JWT_SECRET"] = "test-secret"
os.makedirs(os.environ["CAMINHOS_SCANS_DIR"], exist_ok=True)


@pytest.fixture(autouse=True)
def _reset_db():
    """Limpa tabelas e reinicia contador antes de cada teste."""
    # Import tardio para usar config já ajustada
    from sqlalchemy import text
    from app.db import engine, init_db
    init_db()
    with engine.begin() as conn:
        for tbl in ("scan_items", "scan_jobs", "submissions", "users", "app_settings"):
            conn.execute(text(f"DELETE FROM {tbl}"))
        conn.execute(text("UPDATE sequence_counter SET next_value = 1 WHERE id = 1"))
    yield


@pytest.fixture()
def client():
    from fastapi.testclient import TestClient
    from app.main import app

    with TestClient(app) as c:
        yield c

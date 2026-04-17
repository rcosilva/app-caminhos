"""Configuração lida de variáveis de ambiente (com fallback para defaults de dev)."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # backend/

DB_PATH = Path(os.environ.get("CAMINHOS_DB_PATH", BASE_DIR / "data" / "caminhos.db"))
SCANS_DIR = Path(os.environ.get("CAMINHOS_SCANS_DIR", BASE_DIR / "data" / "scans"))
JWT_SECRET = os.environ.get("CAMINHOS_JWT_SECRET", "dev-secret-change-me")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_HOURS = int(os.environ.get("CAMINHOS_JWT_EXPIRE_HOURS", "12"))

DB_PATH.parent.mkdir(parents=True, exist_ok=True)
SCANS_DIR.mkdir(parents=True, exist_ok=True)

DB_URL = f"sqlite:///{DB_PATH.as_posix()}"

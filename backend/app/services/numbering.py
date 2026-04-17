"""Numeração global contínua (sequência única, atômica).

Usa `UPDATE ... RETURNING` do SQLite (disponível a partir do 3.35) para
incrementar o contador e retornar o valor consumido numa só operação.
"""
from sqlalchemy import text
from sqlalchemy.orm import Session


def next_numero(db: Session) -> int:
    """Consome o próximo número global e retorna-o (1, 2, 3, ...)."""
    row = db.execute(
        text(
            "UPDATE sequence_counter SET next_value = next_value + 1 "
            "WHERE id = 1 RETURNING next_value - 1"
        )
    ).first()
    if row is None:
        # fallback caso a linha inicial não exista (init_db cria)
        db.execute(text("INSERT INTO sequence_counter (id, next_value) VALUES (1, 2)"))
        return 1
    return int(row[0])


def peek_numero(db: Session) -> int:
    """Retorna o próximo número sem consumir (para preview na UI)."""
    row = db.execute(text("SELECT next_value FROM sequence_counter WHERE id = 1")).first()
    return int(row[0]) if row else 1

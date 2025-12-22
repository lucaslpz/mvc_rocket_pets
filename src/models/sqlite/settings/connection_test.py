"""Testes do handler de conexão com o banco SQLite."""

import pytest
from sqlalchemy.engine import Engine
from .connection import db_connection_handler


@pytest.mark.skip(reason="Interação direta com o banco de dados")
def test_connect_to_db():
    """Deve criar uma engine válida de conexão com o banco."""
    assert db_connection_handler.get_engine() is None

    db_connection_handler.connect_to_db()
    db_engine = db_connection_handler.get_engine()

    assert db_engine is not None
    assert isinstance(db_engine, Engine)

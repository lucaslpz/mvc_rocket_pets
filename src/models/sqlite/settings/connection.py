"""Módulo responsável pela configuração da conexão com o banco SQLite."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

class DBConnectionHandler:
    """Gerencia a conexão com o banco de dados SQLite."""

    def __init__(self) -> None:
        """Inicializa o handler de conexão."""
        self.__connection_string = "sqlite:///storage.db"
        self.__engine = None
        self.session = None

    def connect_to_db(self):
        """Cria a engine de conexão com o banco."""
        self.__engine = create_engine(self.__connection_string)

    def get_engine(self):
        """Retorna a engine de conexão."""
        return self.__engine
    
    def __enter__(self):
        session_maker = sessionmaker()
        self.session = session_maker(bind=self.__engine)
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.session.close()
        
db_connection_handler = DBConnectionHandler()

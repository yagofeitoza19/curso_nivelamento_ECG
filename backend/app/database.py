from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
import os

# Pega a URL do banco das variáveis de ambiente
DATABASE_URL: str = os.environ["DATABASE_URL"]
# Classe base para os modelos ORM
class Base(DeclarativeBase):
    pass
# O motor que gerencia as conexões
engine = create_engine(DATABASE_URL, echo=True)
# Uma fábrica para criar novas sessões
SessionLocal = sessionmaker(
autocommit=False, autoflush=False, bind=engine)

def get_db(): # Dependência do FastAPI para gerenciar o ciclo de vida da sessão
    db = SessionLocal() # Cria a sessão
    try:
        yield db # Disponibiliza a sessão para a rota
    finally:
        db.close() # Fecha a sessão ao final da requisição
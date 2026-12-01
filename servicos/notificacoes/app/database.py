"""Banco do serviço de Notificações. Nenhum outro serviço acessa este banco."""
from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import DATABASE_URL
from helpdesk_comum.banco import opcoes_do_motor, url_do_banco

URL_DO_BANCO = url_do_banco(DATABASE_URL)
engine = create_engine(URL_DO_BANCO, **opcoes_do_motor(URL_DO_BANCO))
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """Abre uma sessão por requisição e fecha no final."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def verificar() -> None:
    """Usado pelo GET /saude: falha se o banco não responder."""
    with engine.connect() as conexao:
        conexao.execute(text("SELECT 1"))

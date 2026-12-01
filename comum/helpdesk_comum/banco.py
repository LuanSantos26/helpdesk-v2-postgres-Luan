"""Endereço do banco de cada serviço.

A senha do banco não fica no DATABASE_URL nem no docker-compose.yml: ela é lida
de um arquivo (BANCO_SENHA_ARQUIVO), gerado na primeira subida pelo contêiner
"segredos" e montado só para leitura. Sem BANCO_SENHA_ARQUIVO (por exemplo,
nos testes com SQLite), o DATABASE_URL é usado como está.
"""
import os
from pathlib import Path

from sqlalchemy.engine import URL, make_url


def url_do_banco(padrao: str) -> URL:
    url = make_url(os.getenv("DATABASE_URL", padrao))
    arquivo = os.getenv("BANCO_SENHA_ARQUIVO")
    if arquivo:
        url = url.set(password=Path(arquivo).read_text().strip())
    return url


def opcoes_do_motor(url: URL) -> dict:
    if url.get_backend_name() == "sqlite":
        return {"connect_args": {"check_same_thread": False}}
    # PostgreSQL: confere a conexão antes de usar (o banco pode ter reiniciado)
    return {"pool_pre_ping": True, "pool_size": 5, "max_overflow": 5}

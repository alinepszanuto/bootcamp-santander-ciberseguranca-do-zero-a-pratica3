import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    """Autentica sem concatenar dados fornecidos pelo usuário no SQL."""
    query = """
        SELECT 1
        FROM usuarios
        WHERE username = ? AND password = ?
        LIMIT 1
    """

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        resultado = conexao.execute(query, (usuario, senha)).fetchone()

    return "Acesso Permitido!" if resultado else "Acesso Negado."
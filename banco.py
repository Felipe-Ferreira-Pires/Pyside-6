import sqlite3
from pathlib import Path


CAMINHO_BANCO = Path(__file__).resolve().parent / "cadastros.db"

def criar_banco():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor=conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cadastros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            idade INTEGER,
            area text,
            curso TEXT,
            formato TEXT,
            email TEXT,
            contato TEXT,
            senha TEXT
        )
        """)

    conexao.commit()
    conexao.close()

def salvar_cadastro(nome, idade, area, curso, formato, email, contato, senha):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor=conexao.cursor()

    cursor.execute("""
        INSERT INTO cadastros
        (nome, idade, area, curso, formato, email, contato, senha)
        VALUES (?,?,?,?,?,?,?,?)
    """, (nome, idade, area, curso, formato, email, contato, senha))
    
    conexao.commit()
    conexao.close()


def verificar_login(email, senha):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor=conexao.cursor()

    cursor.execute(
      "SELECT nome, idade, area, curso, formato, email, contato FROM cadastros WHERE email=? AND senha=?",
      (email,senha)  
    )
    usuario= cursor.fetchone()

    conexao.commit()
    conexao.close()
    return usuario
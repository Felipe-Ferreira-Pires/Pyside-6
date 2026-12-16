import sqlite3
from banco import CAMINHO_BANCO

conexao = sqlite3.connect(CAMINHO_BANCO)

cursor=conexao.cursor()

cursor.execute("SELECT * FROM cadastros")

registros = cursor.fetchall()

for registro in registros:
    print(registro)

conexao.close()


"""
database.py
Camada de acesso ao banco de dados SQLite.
Responsável apenas por CRUD (Create, Read, Update, Delete) das notas.
Não sabe nada sobre HTTP, rotas ou IA — só conversa com o banco.
"""

import sqlite3
from datetime import datetime

NOME_BANCO = "diario.db"


def conectar():
    """Cria e retorna uma conexão com o banco de dados SQLite."""
    conexao = sqlite3.connect(NOME_BANCO)
    conexao.row_factory = sqlite3.Row  # permite acessar colunas pelo nome (ex: linha["titulo"])
    return conexao


def inicializar_banco():
    """Cria a tabela 'notas' caso ela ainda não exista."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            conteudo TEXT NOT NULL,
            sentimento TEXT,
            data_criacao TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()


def criar_nota(titulo, conteudo, sentimento=None):
    """Insere uma nova nota no banco. Retorna o id da nota criada."""
    conexao = conectar()
    cursor = conexao.cursor()
    data_criacao = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO notas (titulo, conteudo, sentimento, data_criacao) VALUES (?, ?, ?, ?)",
        (titulo, conteudo, sentimento, data_criacao)
    )
    conexao.commit()
    id_gerado = cursor.lastrowid
    conexao.close()
    return id_gerado


def listar_notas():
    """Retorna todas as notas cadastradas, da mais recente para a mais antiga."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM notas ORDER BY id DESC")
    notas = cursor.fetchall()
    conexao.close()
    return [dict(nota) for nota in notas]


def buscar_nota_por_id(id_nota):
    """Retorna uma única nota pelo id, ou None se não existir."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM notas WHERE id = ?", (id_nota,))
    nota = cursor.fetchone()
    conexao.close()
    return dict(nota) if nota else None


def atualizar_nota(id_nota, titulo, conteudo, sentimento=None):
    """Atualiza título, conteúdo e sentimento de uma nota existente.
    Retorna True se alguma linha foi alterada, False se o id não existe."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "UPDATE notas SET titulo = ?, conteudo = ?, sentimento = ? WHERE id = ?",
        (titulo, conteudo, sentimento, id_nota)
    )
    conexao.commit()
    alterou = cursor.rowcount > 0
    conexao.close()
    return alterou


def deletar_nota(id_nota):
    """Remove uma nota pelo id. Retorna True se apagou, False se o id não existia."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM notas WHERE id = ?", (id_nota,))
    conexao.commit()
    apagou = cursor.rowcount > 0
    conexao.close()
    return apagou
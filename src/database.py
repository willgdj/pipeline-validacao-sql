import sqlite3
from pathlib import Path


def conectar_banco(caminho_db: str = "dados_pipeline.db") -> sqlite3.Connection:
    conexao = sqlite3.connect(caminho_db)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabelas(conexao: sqlite3.Connection, caminho_schema: str = "sql/schema.sql") -> None:
    script_sql = Path(caminho_schema).read_text(encoding="utf-8")
    conexao.executescript(script_sql)
    conexao.commit()


def salvar_registro_valido(conexao: sqlite3.Connection, dados: dict) -> None:
    with conexao:
        conexao.execute(
            """
            INSERT INTO registros_validos (data_movimento, categoria, descricao, valor, tipo)
            VALUES (:data_movimento, :categoria, :descricao, :valor, :tipo)
            """,
            dados,
        )


def salvar_registro_rejeitado(
    conexao: sqlite3.Connection, dados_originais: str, motivo_rejeicao: str
) -> None:
    with conexao:
        conexao.execute(
            """
            INSERT INTO logs_rejeitados (dados_originais, motivo_rejeicao)
            VALUES (?, ?)
            """,
            (dados_originais, motivo_rejeicao),
        )
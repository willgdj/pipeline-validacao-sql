import csv
from pathlib import Path

from src.database import (
    conectar_banco,
    criar_tabelas,
    salvar_registro_rejeitado,
    salvar_registro_valido,
)
from src.relatorio import gerar_relatorio
from src.validator import validar_movimento


def executar_pipeline(caminho_csv: str = "data/movimentacoes.csv") -> None:
    arquivo_csv = Path(caminho_csv)
    if not arquivo_csv.exists():
        print(f"Arquivo CSV nao encontrado em: {arquivo_csv}")
        return

    conexao = conectar_banco()
    criar_tabelas(conexao)

    total_validos = 0
    total_rejeitados = 0

    with open(arquivo_csv, mode="r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            valido, motivo, dados = validar_movimento(linha)
            if valido and dados:
                salvar_registro_valido(conexao, dados)
                total_validos += 1
            else:
                salvar_registro_rejeitado(conexao, str(linha), motivo)
                total_rejeitados += 1

    print(f"Pipeline finalizado: {total_validos} validos | {total_rejeitados} rejeitados.")

    resumo = conexao.execute(
        """
        SELECT tipo, COUNT(*) AS quantidade, ROUND(SUM(valor), 2) AS total
        FROM registros_validos
        GROUP BY tipo
        """
    ).fetchall()

    for item in resumo:
        print(
            f"- {item['tipo'].upper()}: {item['quantidade']} registro(s) | "
            f"Total acumulado: R$ {item['total']:.2f}"
        )

    gerar_relatorio(
        conexao=conexao,
        caminho_sql=Path("sql/consultas_analise.sql"),
        caminho_csv_saida=Path("data/relatorio_analise.csv"),
    )

    conexao.close()


if __name__ == "__main__":
    executar_pipeline()
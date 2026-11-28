import csv
from pathlib import Path

# Módulos internos responsáveis por persistência, relatório e regras de validação
from src.database import (
    conectar_banco,
    criar_tabelas,
    salvar_registro_rejeitado,
    salvar_registro_valido,
)
from src.relatorio import gerar_relatorio
from src.validator import validar_movimento


def executar_pipeline(caminho_csv: str = "data/movimentacoes.csv") -> None:
    """Executa o fluxo completo: lê o CSV, valida os dados, salva no banco e gera o relatório."""
    arquivo_csv = Path(caminho_csv)

    # Interrompe a execução cedo caso o arquivo de entrada não exista
    if not arquivo_csv.exists():
        print(f"Arquivo CSV nao encontrado em: {arquivo_csv}")
        return

    # Abre a conexão com o banco e garante que as tabelas necessárias existem
    conexao = conectar_banco()
    criar_tabelas(conexao)

    total_validos = 0
    total_rejeitados = 0

    # Lê o CSV linha a linha mapeando cada coluna pelo nome do cabeçalho
    with open(arquivo_csv, mode="r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            valido, motivo, dados = validar_movimento(linha)

            if valido and dados:
                salvar_registro_valido(conexao, dados)
                total_validos += 1
            else:
                # Registra o motivo da falha para auditoria e análise posterior
                salvar_registro_rejeitado(conexao, str(linha), motivo)
                total_rejeitados += 1

    print(f"Pipeline finalizado: {total_validos} validos | {total_rejeitados} rejeitados.")

    # Agrega os registros válidos por tipo (ex.: entrada/saída) para exibir o resumo no terminal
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

    # Gera o relatório analítico e exporta o CSV antes de encerrar a conexão com o banco
    gerar_relatorio(
        conexao=conexao,
        caminho_sql=Path("sql/consultas_analise.sql"),
        caminho_csv_saida=Path("data/relatorio_analise.csv"),
    )

    conexao.close()


# Garante que o pipeline só rode automaticamente quando o arquivo for executado diretamente
if __name__ == "__main__":
    executar_pipeline()
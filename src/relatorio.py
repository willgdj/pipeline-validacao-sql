import csv
import sqlite3
from pathlib import Path


def carregar_consultas_sql(caminho_sql: Path) -> dict[str, str]:
    """Lê consultas separadas por comentários '-- consulta: nome'."""
    conteudo = caminho_sql.read_text(encoding="utf-8")
    consultas: dict[str, str] = {}
    nome_atual: str | None = None
    linhas_atuais: list[str] = []

    for linha in conteudo.splitlines():
        linha_limpa = linha.strip()
        if linha_limpa.startswith("-- consulta:"):
            if nome_atual and linhas_atuais:
                consultas[nome_atual] = "\n".join(linhas_atuais).strip()
            nome_atual = linha_limpa.split(":", 1)[1].strip()
            linhas_atuais = []
        else:
            linhas_atuais.append(linha)

    if nome_atual and linhas_atuais:
        consultas[nome_atual] = "\n".join(linhas_atuais).strip()

    return consultas


def calcular_taxa_rejeicao(conexao: sqlite3.Connection) -> dict[str, float | int]:
    """Calcula o total processado, válidos, rejeitados e a taxa de rejeição (%)."""
    validos = conexao.execute("SELECT COUNT(*) FROM registros_validos").fetchone()[0]
    rejeitados = conexao.execute("SELECT COUNT(*) FROM logs_rejeitados").fetchone()[0]
    total = validos + rejeitados
    taxa = round((rejeitados / total) * 100, 2) if total > 0 else 0.0

    return {
        "total_processados": total,
        "validos": validos,
        "rejeitados": rejeitados,
        "taxa_rejeicao_pct": taxa,
    }


def gerar_relatorio(
    conexao: sqlite3.Connection,
    caminho_sql: Path = Path("sql/consultas_analise.sql"),
    caminho_csv_saida: Path = Path("data/relatorio_analise.csv"),
) -> Path:
    """Executa as consultas SQL, exibe o relatório no terminal e salva em CSV."""
    consultas = carregar_consultas_sql(caminho_sql)
    metricas = calcular_taxa_rejeicao(conexao)

    gastos_categoria = (
        conexao.execute(consultas["gastos_categoria"]).fetchall()
        if "gastos_categoria" in consultas
        else []
    )
    motivos_rejeicao = (
        conexao.execute(consultas["motivos_rejeicao"]).fetchall()
        if "motivos_rejeicao" in consultas
        else []
    )

    print("\n=== RELATÓRIO ANALÍTICO DO PIPELINE ===")
    print(
        f"Total processados: {metricas['total_processados']} | "
        f"Válidos: {metricas['validos']} | "
        f"Rejeitados: {metricas['rejeitados']} | "
        f"Taxa de rejeição: {metricas['taxa_rejeicao_pct']:.2f}%"
    )

    print("\n-- Gastos por categoria (saídas) --")
    if gastos_categoria:
        for categoria, qtd_itens, total_gasto in gastos_categoria:
            print(f"- {categoria}: {qtd_itens} item(ns) | R$ {total_gasto:.2f}")
    else:
        print("- Sem saídas válidas registradas.")

    print("\n-- Motivos de rejeição --")
    if motivos_rejeicao:
        for motivo, ocorrencias in motivos_rejeicao:
            print(f"- {motivo}: {ocorrencias} ocorrência(s)")
    else:
        print("- Nenhum registro rejeitado.")

    caminho_csv_saida.parent.mkdir(parents=True, exist_ok=True)
    with caminho_csv_saida.open("w", newline="", encoding="utf-8") as arquivo_csv:
        escritor = csv.writer(arquivo_csv)
        escritor.writerow(["secao", "chave", "quantidade", "valor_ou_percentual"])

        escritor.writerow(
            [
                "resumo_geral",
                "taxa_rejeicao_percentual",
                metricas["rejeitados"],
                f"{metricas['taxa_rejeicao_pct']:.2f}",
            ]
        )

        for categoria, qtd_itens, total_gasto in gastos_categoria:
            escritor.writerow(
                ["gastos_categoria", categoria, qtd_itens, f"{total_gasto:.2f}"]
            )

        for motivo, ocorrencias in motivos_rejeicao:
            escritor.writerow(["motivos_rejeicao", motivo, ocorrencias, ""])

    print(f"\nRelatório CSV exportado para: {caminho_csv_saida}")
    return caminho_csv_saida
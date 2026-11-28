from datetime import datetime

# Conjuntos usados para validar e padronizar os valores aceitos nas colunas do CSV
CATEGORIAS_PERMITIDAS = {
    "alimentacao",
    "transporte",
    "moradia",
    "saude",
    "lazer",
    "renda",
    "outros",
}

TIPOS_PERMITIDOS = {"entrada", "saida"}


def validar_movimento(linha: dict) -> tuple[bool, str, dict | None]:
    """
    Valida uma linha lida do CSV.
    Retorna: (valido, motivo_erro, dados_padronizados)
    """
    # Garante que a data exista e siga estritamente o formato ISO (AAAA-MM-DD)
    data_str = (linha.get("data_movimento") or "").strip()
    try:
        datetime.strptime(data_str, "%Y-%m-%d")
    except ValueError:
        return False, f"Data invalida ou fora do padrao AAAA-MM-DD: '{data_str}'", None

    # Normaliza espaços e caixa baixa antes de checar a lista de categorias válidas
    categoria = (linha.get("categoria") or "").strip().lower()
    if categoria not in CATEGORIAS_PERMITIDAS:
        return False, f"Categoria nao permitida: '{categoria}'", None

    # Normaliza o tipo de movimentação para aceitar apenas 'entrada' ou 'saida'
    tipo = (linha.get("tipo") or "").strip().lower()
    if tipo not in TIPOS_PERMITIDOS:
        return False, f"Tipo invalido (use 'entrada' ou 'saida'): '{tipo}'", None

    # Aceita vírgula como separador decimal (comum em planilhas/CSV em português)
    valor_bruto = str(linha.get("valor") or "").strip().replace(",", ".")
    try:
        valor = float(valor_bruto)
    except ValueError:
        return False, f"Valor nao numerico: '{linha.get('valor')}'", None

    # Rejeita valores zerados ou negativos para evitar lançamentos inválidos
    if valor <= 0:
        return False, f"Valor deve ser maior que zero: {valor}", None

    descricao = (linha.get("descricao") or "").strip()

    # Monta o dicionário limpo e tipado pronto para persistência no banco
    dados_padronizados = {
        "data_movimento": data_str,
        "categoria": categoria,
        "descricao": descricao,
        "valor": round(valor, 2),
        "tipo": tipo,
    }
    return True, "", dados_padronizados
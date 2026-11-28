from datetime import datetime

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
    data_str = (linha.get("data_movimento") or "").strip()
    try:
        datetime.strptime(data_str, "%Y-%m-%d")
    except ValueError:
        return False, f"Data invalida ou fora do padrao AAAA-MM-DD: '{data_str}'", None

    categoria = (linha.get("categoria") or "").strip().lower()
    if categoria not in CATEGORIAS_PERMITIDAS:
        return False, f"Categoria nao permitida: '{categoria}'", None

    tipo = (linha.get("tipo") or "").strip().lower()
    if tipo not in TIPOS_PERMITIDOS:
        return False, f"Tipo invalido (use 'entrada' ou 'saida'): '{tipo}'", None

    valor_bruto = str(linha.get("valor") or "").strip().replace(",", ".")
    try:
        valor = float(valor_bruto)
    except ValueError:
        return False, f"Valor nao numerico: '{linha.get('valor')}'", None

    if valor <= 0:
        return False, f"Valor deve ser maior que zero: {valor}", None

    descricao = (linha.get("descricao") or "").strip()

    dados_padronizados = {
        "data_movimento": data_str,
        "categoria": categoria,
        "descricao": descricao,
        "valor": round(valor, 2),
        "tipo": tipo,
    }
    return True, "", dados_padronizados
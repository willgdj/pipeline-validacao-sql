from src.validator import validar_movimento


def test_movimento_valido_com_ponto():
    linha = {
        "data_movimento": "2026-11-05",
        "categoria": "Renda",
        "descricao": "Salario",
        "valor": "3200.00",
        "tipo": "ENTRADA",
    }
    valido, motivo, dados = validar_movimento(linha)

    assert valido is True
    assert motivo == ""
    assert dados == {
        "data_movimento": "2026-11-05",
        "categoria": "renda",
        "descricao": "Salario",
        "valor": 3200.0,
        "tipo": "entrada",
    }


def test_movimento_valido_com_virgula():
    linha = {
        "data_movimento": "2026-11-07",
        "categoria": "alimentacao",
        "descricao": "Supermercado",
        "valor": "245,80",
        "tipo": "saida",
    }
    valido, motivo, dados = validar_movimento(linha)

    assert valido is True
    assert motivo == ""
    assert dados is not None
    assert dados["valor"] == 245.8


def test_data_invalida():
    linha = {
        "data_movimento": "2026-99-01",
        "categoria": "alimentacao",
        "descricao": "Data invalida",
        "valor": "35.00",
        "tipo": "saida",
    }
    valido, motivo, dados = validar_movimento(linha)

    assert valido is False
    assert dados is None
    assert "Data invalida" in motivo


def test_categoria_invalida():
    linha = {
        "data_movimento": "2026-11-15",
        "categoria": "categoria_desconhecida",
        "descricao": "Erro categoria",
        "valor": "20.00",
        "tipo": "saida",
    }
    valido, motivo, dados = validar_movimento(linha)

    assert valido is False
    assert dados is None
    assert "Categoria nao permitida" in motivo


def test_valor_menor_ou_igual_a_zero():
    linha = {
        "data_movimento": "2026-11-18",
        "categoria": "moradia",
        "descricao": "Valor negativo",
        "valor": "-15.00",
        "tipo": "saida",
    }
    valido, motivo, dados = validar_movimento(linha)

    assert valido is False
    assert dados is None
    assert "maior que zero" in motivo
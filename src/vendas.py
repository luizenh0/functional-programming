# Dados no código
VENDAS_FIXAS = [
    {"produto": "Camiseta", "preco": 50.0, "quantidade": 2},
    {"produto": "Calça", "preco": 120.0, "quantidade": 1},
    {"produto": "Boné", "preco": 35.0, "quantidade": 3},
    {"produto": "Tênis", "preco": 200.0, "quantidade": 1},
]


def carregar_vendas():
    return [venda for venda in VENDAS_FIXAS]


def calcular_total_vendas(vendas):
    if not vendas:
        return 0.0
    return sum(venda["preco"] * venda["quantidade"] for venda in vendas)


def calcular_quantidade_total(vendas):
    if not vendas:
        return 0
    return sum(venda["quantidade"] for venda in vendas)


def obter_lista_valores_vendas(vendas):
    return [venda["preco"] * venda["quantidade"] for venda in vendas]

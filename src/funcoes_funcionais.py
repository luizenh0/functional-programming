def ordenar_produtos_por_quantidade(vendas):
    # FUNÇÃO LAMBDA: Para ordenar produtos por quantidade de vendas
    produtos_ordenados = sorted(vendas, key=lambda x: x["quantidade"], reverse=True)
    return produtos_ordenados


def criar_calculadora_media():
    contador_chamadas = 0

    def calcular_media(valores):
        nonlocal contador_chamadas
        contador_chamadas += 1

        if not valores:
            return 0.0

        media = sum(valores) / len(valores)
        print(f"[Closure] Cálculo de média executado {contador_chamadas}x")
        return media

    # Retorna a função interna (closure)
    return calcular_media


def aplicar_operacao(dados, operacao):
    if not dados:
        return None

    print(f"[Alta Ordem] Aplicando operação: {operacao.__name__}")
    return operacao(dados)


def criar_filtro_por_preco(preco_minimo):
    """
    CLOSURE: Cria uma função de filtro baseada em preço mínimo"""

    def filtrar(vendas):
        return [venda for venda in vendas if venda["preco"] >= preco_minimo]

    return filtrar


# Funções auxiliares para usar com função de alta ordem
def somar_todos(valores):
    return sum(valores)


def contar_elementos(valores):
    return len(valores)


def encontrar_maximo(valores):
    return max(valores) if valores else 0

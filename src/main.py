#!/usr/bin/env python3
from funcoes_funcionais import (
    aplicar_operacao,
    contar_elementos,
    criar_calculadora_media,
    encontrar_maximo,
    ordenar_produtos_por_quantidade,
    somar_todos,
)
from vendas import calcular_total_vendas, carregar_vendas, obter_lista_valores_vendas


def exibir_cabecalho():
    print("=" * 60)
    print("SISTEMA DE ANÁLISE DE VENDAS")
    print("Programação Funcional - Python")
    print("=" * 60)
    print()


def exibir_dados_vendas(vendas):
    print("DADOS DE VENDAS CARREGADOS:")
    print("-" * 50)
    for i, venda in enumerate(vendas, 1):
        valor_total = venda["preco"] * venda["quantidade"]
        print(
            f"{i:2}. {venda['produto']:<20} | "
            f"R$ {venda['preco']:>8.2f} | "
            f"Qtd: {venda['quantidade']:>3} | "
            f"Total: R$ {valor_total:>8.2f}"
        )
    print()


def exibir_produtos_mais_vendidos(vendas_ordenadas):
    print("PRODUTOS MAIS VENDIDOS (por quantidade):")
    print("-" * 50)
    for i, venda in enumerate(vendas_ordenadas[:5], 1):  # Top 5
        print(f"{i}º lugar: {venda['produto']:<20} - {venda['quantidade']:>3} unidades")
    print()


def exibir_estatisticas(vendas):
    print("ESTATÍSTICAS DE VENDAS:")
    print("-" * 50)

    # Cálculo do total usando função tradicional
    total_vendas = calcular_total_vendas(vendas)
    print(f" Valor Total das Vendas: R$ {total_vendas:,.2f}")

    # Lista de valores individuais de vendas
    valores_vendas = obter_lista_valores_vendas(vendas)

    # Usando CLOSURE para calcular média
    calculadora_media = criar_calculadora_media()
    media_vendas = calculadora_media(valores_vendas)
    print(f" Média das Vendas: R$ {media_vendas:,.2f}")

    # Usando FUNÇÃO DE ALTA ORDEM para outras estatísticas
    total_com_alta_ordem = aplicar_operacao(valores_vendas, somar_todos)
    quantidade_produtos = aplicar_operacao(vendas, contar_elementos)
    maior_venda = aplicar_operacao(valores_vendas, encontrar_maximo)

    print(f" Quantidade de Produtos: {quantidade_produtos}")
    print(f" Maior Venda Individual: R$ {maior_venda:,.2f}")
    print(f" Total (via Alta Ordem): R$ {total_com_alta_ordem:,.2f}")
    print()


def main():
    try:
        exibir_cabecalho()

        # Carrega dados das vendas embarcados
        print("Carregando dados de vendas...")
        vendas = carregar_vendas()

        if not vendas:
            print("Nenhum dado de vendas foi carregado.")
            return

        print(f" {len(vendas)} registros de vendas carregados com sucesso!\n")

        exibir_dados_vendas(vendas)

        # Ordena produtos por quantidade usando LAMBDA
        print("Ordenando produtos por quantidade vendida...")
        vendas_ordenadas = ordenar_produtos_por_quantidade(vendas)
        exibir_produtos_mais_vendidos(vendas_ordenadas)

        # Calcula e exibe estatísticas usando conceitos funcionais
        exibir_estatisticas(vendas)

    except Exception as e:
        print(f"Erro durante execução: {e}")


if __name__ == "__main__":
    main()

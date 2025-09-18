#!/usr/bin/env python3

import os
import sys
import unittest

# Configuração simples de paths
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)  # Vai para a raiz do projeto
src_dir = os.path.join(project_root, "src")

# Adiciona src ao path se não estiver
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

print(f"Diretório atual: {current_dir}")
print(f"Diretório src: {src_dir}")
print(
    f"Arquivos em src: {os.listdir(src_dir) if os.path.exists(src_dir) else 'Diretório não encontrado'}"
)

import funcoes_funcionais

# Importações diretas (sem try/except para ver o erro real)
import vendas


class TestVendas(unittest.TestCase):
    """Classe de testes para funcionalidades de vendas"""

    def setUp(self):
        """Configura dados de teste antes de cada teste"""
        self.vendas_teste = [
            {"produto": "Produto A", "preco": 100.0, "quantidade": 10},
            {"produto": "Produto B", "preco": 50.0, "quantidade": 20},
            {"produto": "Produto C", "preco": 200.0, "quantidade": 5},
        ]

    def test_carregar_vendas(self):
        dados_teste = self.vendas_teste
        self.assertIsInstance(dados_teste, list)
        if dados_teste:
            primeiro_item = dados_teste[0]
            self.assertIn("produto", primeiro_item)
            self.assertIn("preco", primeiro_item)
            self.assertIn("quantidade", primeiro_item)

        print(" Teste de estrutura de dados: PASSOU")

    def test_calcular_total_vendas(self):
        """Testa o cálculo do total de vendas"""
        total_esperado = (
            (100.0 * 10) + (50.0 * 20) + (200.0 * 5)
        )  # 1000 + 1000 + 1000 = 3000
        total_calculado = vendas.calcular_total_vendas(self.vendas_teste)

        self.assertEqual(total_calculado, total_esperado)

        # Teste com lista vazia
        total_vazio = vendas.calcular_total_vendas([])
        self.assertEqual(total_vazio, 0.0)

        print(f" Teste de cálculo total: PASSOU (Total: R$ {total_calculado:.2f})")

    def test_ordenacao_por_quantidade(self):
        """Testa a ordenação usando lambda"""
        vendas_ordenadas = funcoes_funcionais.ordenar_produtos_por_quantidade(
            self.vendas_teste
        )

        # Verifica se mantém o mesmo número de itens
        self.assertEqual(len(vendas_ordenadas), len(self.vendas_teste))

        # Verifica se está ordenado (maior quantidade primeiro)
        self.assertEqual(vendas_ordenadas[0]["quantidade"], 20)  # Produto B
        self.assertEqual(vendas_ordenadas[1]["quantidade"], 10)  # Produto A
        self.assertEqual(vendas_ordenadas[2]["quantidade"], 5)  # Produto C

        print(" Teste de ordenação (lambda): PASSOU")

    def test_calcular_media_closure(self):
        """Testa o cálculo de média usando closure"""
        calculadora = funcoes_funcionais.criar_calculadora_media()

        valores_teste = [100.0, 200.0, 300.0]  # Média = 200.0
        media = calculadora(valores_teste)

        self.assertEqual(media, 200.0)

        # Teste com lista vazia
        media_vazia = calculadora([])
        self.assertEqual(media_vazia, 0.0)

        print(f" Teste de média (closure): PASSOU (Média: {media})")

    def test_funcao_alta_ordem(self):
        """Testa função de alta ordem"""
        valores_teste = [10, 20, 30, 40]

        # Testa aplicação de soma
        resultado_soma = funcoes_funcionais.aplicar_operacao(
            valores_teste, funcoes_funcionais.somar_todos
        )
        self.assertEqual(resultado_soma, 100)

        # Testa com lista vazia
        resultado_vazio = funcoes_funcionais.aplicar_operacao(
            [], funcoes_funcionais.somar_todos
        )
        self.assertIsNone(resultado_vazio)

        print(f" Teste de função alta ordem: PASSOU (Soma: {resultado_soma})")

    def test_obter_valores_vendas(self):
        """Testa a extração de valores de vendas (list comprehension indireta)"""
        valores = vendas.obter_lista_valores_vendas(self.vendas_teste)

        valores_esperados = [1000.0, 1000.0, 1000.0]  # 100*10, 50*20, 200*5

        self.assertEqual(valores, valores_esperados)
        self.assertIsInstance(valores, list)

        print(f" Teste de valores de vendas: PASSOU (Valores: {valores})")


def main():
    """Executa todos os testes"""
    print(" EXECUTANDO TESTES DO SISTEMA DE VENDAS")
    print("=" * 50)

    # Cria a suite de testes
    suite = unittest.TestLoader().loadTestsFromTestCase(TestVendas)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("\n" + "=" * 50)
    if result.wasSuccessful():
        print(" Todos os testes passaram!")
    else:
        print("Alguns testes falharam!")

    print(" Conceitos funcionais testados:")
    print("   • List Comprehension (indiretamente)")
    print("   • Lambda (ordenação)")
    print("   • Closure (calculadora)")
    print("   • Função de Alta Ordem (operações)")


if __name__ == "__main__":
    main()

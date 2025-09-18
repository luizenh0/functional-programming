#!/usr/bin/env python3
"""
Script para executar todos os testes com pytest
Execute este arquivo a partir do diretório raiz do projeto
"""

import os
import sys

import pytest

# Configura os paths
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, "src")

# Adiciona src ao sys.path
sys.path.insert(0, src_dir)

if __name__ == "__main__":
    print(" Executando testes com pytest...")
    print(f"Diretório atual: {current_dir}")
    print(f"Diretório src: {src_dir}")

    # Roda todos os testes dentro da pasta tests/
    exit_code = pytest.main(["-v", "tests"])

    if exit_code == 0:
        print("Todos os testes passaram com sucesso!")
    else:
        print("Alguns testes falharam.")

    sys.exit(exit_code)

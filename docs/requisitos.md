# Documento de Requisitos - Sistema de Análise de Vendas

## Integrantes, Matriculas e Papeis
- **Pessoa 1**: Isadora Lanne Aguiar de Castro (Matrícula: 2323864) - Analista de Requisitos e Documentação
- **Pessoa 2**: Luiz Henrique Lopes (Matrícula: 2326254)  - Responsável pelo desenvolvimento (parte 1) e Analista de Requisitos
- **Pessoa 3**: Anyele Ventura Lima (Matrícula: 2323813) - Responsável pelo desenvolvimento (parte 2)
- **Pessoa 4**: Silvanir Nascimento dos Santos (Matrícula: 2326784) - Testadora e Validação de Qualidade (Desenvolvimento de testes unitários)

## Requisitos Funcionais

### RF01 - Carregar dados de vendas
**Descrição**: O sistema deve carregar dados de vendas definidos diretamente no código.
**Implementação**: Constante `VENDAS_FIXAS` no arquivo `src/vendas.py`

### RF02 - Calcular soma total de vendas
**Descrição**: O sistema deve calcular a soma total de vendas (quantidade × preço).
**Implementação**: Função `calcular_total_vendas()` no arquivo `src/vendas.py`

### RF03 - Calcular média das vendas
**Descrição**: O sistema deve calcular a média das vendas.
**Implementação**: Função `criar_calculadora_media()` (closure) no arquivo `src/funcoes_funcionais.py`

### RF04 - Exibir produtos mais vendidos
**Descrição**: O sistema deve exibir os produtos ordenados por quantidade de vendas.
**Implementação**: Função `ordenar_produtos_por_quantidade()` no arquivo `src/funcoes_funcionais.py`

## Requisitos Não Funcionais

### RNF01 - Interface de terminal
**Descrição**: O sistema deve rodar em terminal (sem interface gráfica).
**Implementação**: Arquivo `src/main.py` com interface de linha de comando

### RNF02 - Organização em pastas
**Descrição**: O código deve estar organizado em estrutura de pastas definida.
**Implementação**: Estrutura de diretórios conforme especificação

### RNF03 - Linguagem Python 3
**Descrição**: O sistema deve ser implementado em Python 3.
**Implementação**: Todos os arquivos `.py` utilizam Python 3.8+

### RNF04 - Programação Funcional
**Descrição**: O código deve aplicar conceitos de Programação Funcional.
**Implementação**: Conforme mapeamento abaixo

## Mapeamento de Construções Funcionais

### 1. Função Lambda
**Localização**: `src/funcoes_funcionais.py`, função `ordenar_produtos_por_quantidade()`
**Código**: `sorted(vendas, key=lambda x: x['quantidade'], reverse=True)`
**Descrição**: Lambda usada para ordenar produtos por quantidade de vendas

### 2. List Comprehension
**Localização**: `src/vendas.py`
**Código**: `return [venda for venda in VENDAS_FIXAS]`
**Descrição**: List comprehension para manipular e transformar os dados de vendas embutidos no código

### 3. Closure
**Localização**: `src/funcoes_funcionais.py`, função `criar_calculadora_media()`
**Código**: Função interna `calcular_media()` que acessa variável do escopo externo
**Descrição**: Closure para encapsular o cálculo de média com acesso a dados externos

### 4. Função de Alta Ordem
**Localização**: `src/funcoes_funcionais.py`, função `aplicar_operacao()`
**Código**: `return operacao(dados)`
**Descrição**: Função que recebe outra função como parâmetro para aplicar operações de agregação

## Casos de Teste

### CT01 - Carregamento de dados
**Arquivo**: `tests/test_vendas.py`
**Função**: `test_carregar_vendas()`
**Descrição**: Valida se o sistema carrega corretamente os dados definidos no código

### CT02 - Cálculo de total
**Arquivo**: `tests/test_vendas.py`
**Função**: `test_calcular_total_vendas()`
**Descrição**: Valida se o cálculo da soma total está correto

### CT03 - Cálculo de média
**Arquivo**: `tests/test_vendas.py`
**Função**: `test_calcular_media()`
**Descrição**: Valida se o cálculo da média está correto

## Uso de Chatbot
Este projeto foi desenvolvido com auxílio do chatbot Claude (Anthropic) e O chatGPT(Openai). A seguir, detalhamos como a ferramenta foi utilizada e quais foram as respostas obtidas, em conformidade com as diretrizes de transparência.

## 1. Definição dos Requisitos do Projeto

O chatbot foi utilizado na fase inicial para ajudar a estruturar e definir os requisitos funcionais e não funcionais do sistema.

- **Como foi utilizado (Prompt):** Foi solicitado ao chatbot que elaborasse uma estrutura de requisitos para um sistema simples de análise de vendas em Python, com a premissa de que o sistema deveria rodar em terminal e aplicar conceitos de programação funcional. O prompt foi semelhante a:

  *"Estruture os requisitos funcionais e não funcionais para um pequeno projeto acadêmico de análise de vendas. O sistema deve carregar dados fixos, calcular o total e a média de vendas, e listar os produtos mais vendidos. Como requisitos não funcionais, ele deve ser em Python 3, rodar em terminal e aplicar conceitos como lambdas, closures e list comprehensions."*

- **Resposta do Chatbot:** O chatbot forneceu uma lista estruturada que serviu como base para a versão final dos requisitos deste documento. A resposta incluiu sugestões como:
  - **RF01:** Carregar dados de um array de dicionários.
  - **RF02:** Função para calcular a soma total.
  - **RF03:** Função para calcular a média.
  - **RF04:** Função para ordenar produtos.
  - **RNF01:** Interface de linha de comando (CLI).
  - **RNF04:** Uso obrigatório de paradigmas funcionais.

## 2. Mapeamento de Construções Funcionais e Fontes de Pesquisa

O chatbot também foi fundamental para associar os conceitos teóricos de programação funcional com a implementação prática e para encontrar fontes de referência.

- **Como foi utilizado (Prompt):** Foi solicitado que o chatbot gerasse exemplos de código para cada construção funcional (lambda, list comprehension, closure, função de alta ordem) aplicada ao contexto do projeto e que indicasse fontes confiáveis para estudo. O prompt foi similar a:

  *"Para um sistema de vendas, mostre como aplicar: 1- uma função lambda para ordenar uma lista de produtos por quantidade; 2- uma list comprehension para transformar dados; e 3- uma closure para criar uma calculadora de média. Forneça também links de referência para cada um desses conceitos."*

- **Resposta do Chatbot:** O chatbot gerou os trechos de código que foram adaptados e utilizados na seção "Mapeamento de Construções Funcionais". Além disso, para cada conceito, forneceu links para a documentação oficial do Python e para tutoriais de alta qualidade (como Real Python e W3Schools), que foram validados pela equipe e incluídos na seção "Fontes" deste documento.

## Outras Contribuições

Adicionalmente, o chatbot foi utilizado para:

- **Criação de dados fictícios:** Geração da estrutura de dados da constante `VENDAS_FIXAS`.

- **Elaboração da documentação e testes:** Auxílio na redação inicial das descrições e na estrutura dos casos de teste, que foram posteriormente revisados e refinados pela equipe.
- Ajudar na estruturação do projeto conforme especificações
- Elaboração da documentação e testes

## Fontes
**Função Lambda**: (https://docs.python.org/3/howto/sorting.html)
**List Comprehension**: (https://www.w3schools.com/python/python_lists_comprehension.asp)
**Closure**: (*https://realpython.com/python-closure/)
**Função de Alta Ordem**: (https://profound.academy/pt/python-introduction/funcoes-de-alta-ordem-aM3NtqyBIqmUL0cgN99J)
**Pytest**: (https://docs.pytest.org/en/stable/) (https://realpython.com/pytest-python-testing/)

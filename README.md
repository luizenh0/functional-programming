# Projeto Análise de Vendas - Programação Funcional

## Descrição
Sistema simples para análise de vendas desenvolvido em Python utilizando conceitos de Programação Funcional.

### Estrutura do Projeto
```powershell
functional-programming/
├── docs
│ └── requisitos.md
│
├── src
│ ├── __init__.py
│ ├── funcoes_funcionais.py
│ ├── main.py
│ └── vendas.py
│
├── tests
│ ├── __init__.py
│ └── test_vendas.py
│
├── .gitignore
├── README.md
├── requirements.txt
└── run_tests.py
```

### Pré-requisitos
- Python 3.8 ou superior
- pytest 8.4.2 (para executar os testes)
- IDE Recomendada: VS Code com a extensão Python instalada.

### Configuração do Ambiente de Desenvolvimento
Siga estes passos para configurar o projeto localmente. ATENÇÃO: Este projeto requer o uso de um ambiente virtual para garantir o isolamento das dependências e evitar conflitos.
##### TODOS OS COMANDOS PODEM SER EXECUTADOS NO TERMINAL INTEGRADO DO VS CODE

#### 1. Clone o Repositório e Abra no VS Code
```powershell
git clone https://github.com/luizenh0/functional-programming.git
cd functional-programming
```

Ou abra diretamente no VS Code: File → Open Folder → Selecione a pasta functional-programming

#### 2. Abra o Terminal Integrado do VS Code
- Use Ctrl + ' (Windows/Linux) ou Cmd + ' (Mac)
- Ou vá em Terminal → New Terminal

#### 3. Verifique se Está no Diretório Correto
```powershell
pwd  # Linux/Mac
cd   # Windows
```

Deve mostrar o caminho para functional-programming.

#### 4. Crie e Ative um Ambiente Virtual
No Windows (PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

No Linux ou macOS:
```powershell
python -m venv .venv
source .venv/bin/activate
```


#### 5. Instale as Dependências
Com o ambiente virtual ativo, instale todas as dependências necessárias a partir do arquivo requirements.txt.
```powershell
pip install -r requirements.txt
```

##### Verifique se o ambiente virtual está ativado:
- Você deve ver (.venv) no início da linha de comando do terminal do VS Code
- Exemplo: (.venv) PS C:\functional-programming>

#### 6. Configure o VS Code para Usar o Ambiente Virtual
- Pressione Ctrl + Shift + P (Windows/Linux) ou Cmd + Shift + P (Mac)
- Digite: Python: Select Interpreter
- Selecione o interpretador do ambiente virtual: ./venv/Scripts/python.exe (Windows) ou ./venv/bin/python (Linux/Mac)

Atalho útil: Ctrl + Shift + P → Python: Create Terminal cria um terminal já com o ambiente virtual ativado.

##### Observações Importantes para VS Code
- Sempre ative o ambiente virtual no terminal integrado do VS Code antes de executar o projeto
- Use o terminal integrado: Ctrl + ' para abrir/fechar o terminal no VS Code
- Se você fechar o VS Code, ao reabrir precisará ativar o ambiente virtual novamente no terminal
- Extensão Python recomendada: Certifique-se de ter a extensão oficial do Python instalada no VS Code
- O VS Code deve detectar automaticamente o ambiente virtual após a configuração do interpretador

### Execução
IMPORTANTE: Todos os comandos abaixo devem ser executados no terminal integrado do VS Code com o ambiente virtual ativado! Certifique-se de que você está no diretório raiz do projeto antes de executar os comandos.

##### Para Executar o Programa Principal
```powershell
cd src
python main.py
```

#### Para Executar os Testes
Este projeto utiliza testes escritos no formato padrão unittest do Python. Você pode executar esta suíte de testes usando dois executores de teste diferentes diretamente do terminal: o unittest nativo ou o pytest, um executor mais moderno e com relatórios aprimorados.

#### Opção 1: Executando com unittest (Executor Padrão)
A biblioteca unittest já vem com o Python, portanto não é necessária nenhuma instalação. Para rodar os testes, utilize o comando de "descoberta" de testes do Python, que é a forma recomendada:
Para executar todos os testes encontrados na pasta 'tests' (e subpastas):
```powershell
cd ..
python -m unittest discover tests
```

##### Para um relatório mais detalhado:
```powershell
python -m unittest discover tests -v
```


#### Opção 2: Executando com Script/pytest
Este projeto inclui um script run_tests.py que simplifica a execução dos testes.

Executa todos os testes encontrados no projeto com script/pytest:
```powershell
python run_tests.py
```

OU:
```powershell
pytest -v
```

Se não funcionar, tente:
```powershell
python -m pytest tests/test_vendas.py
```

#### Desativar o Ambiente Virtual
Quando terminar de usar o projeto, você pode desativar o ambiente virtual:
```powershell
deactivate
```
### Funcionalidades
- Carrega dados de vendas definidos diretamente no código
- Calcula soma total de vendas
- Calcula média das vendas
- Exibe produtos mais vendidos (ordenados por quantidade)

### Conceitos de Programação Funcional Utilizados
- Função Lambda: Para ordenação de produtos
- List Comprehension: Para transformação dos dados definidos no código
- Closure: Para encapsulamento de cálculos
- Função de Alta Ordem: Para operações de agregação

### Dados de Vendas
Os dados fictícios estão embutidos diretamente no código. Eles ficam definidos na constante VENDAS_FIXAS no arquivo src/vendas.py principal:
```powershell
VENDAS_FIXAS = [
    {"produto": "Camiseta", "preco": 50.0, "quantidade": 2},
    {"produto": "Calça", "preco": 120.0, "quantidade": 1},
    {"produto": "Boné", "preco": 35.0, "quantidade": 3},
    {"produto": "Tênis", "preco": 200.0, "quantidade": 1},
]
```
## Integrantes, Matriculas e Papeis
- **Pessoa 1**: Isadora Lanne Aguiar de Castro (Matrícula: 2323864) - Analista de Requisitos e Documentação
- **Pessoa 2**: Luiz Henrique Lopes (Matrícula: 2326254)  - Responsável pelo desenvolvimento (parte 1) e Analista de Requisitos
- **Pessoa 3**: Anyele Ventura Lima (Matrícula: 2323813) - Responsável pelo desenvolvimento (parte 2)
- **Pessoa 4**: Silvanir Nascimento dos Santos (Matrícula: 2326784) - Testadora e Validação de Qualidade (Desenvolvimento de testes unitários)

### Licença
Este projeto foi desenvolvido como parte da Disciplina de Programação funcional - N704 da Universidade de Fortaleza (UNIFOR). Todos os direitos são reservados à UNIFOR e aos autores do projeto, conforme as diretrizes da instituição.

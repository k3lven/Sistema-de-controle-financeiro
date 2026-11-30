# Sistema de Controle Financeiro

## Descrição

O Sistema de Controle Financeiro é um projeto desenvolvido em Python com o objetivo de auxiliar no gerenciamento de receitas e despesas. O sistema permite cadastrar, consultar, atualizar e excluir movimentações financeiras, além de consultar o saldo e visualizar todas as transações registradas.

## Funcionalidades

- **Receitas:**
  - Cadastrar receitas.
  - Listar receitas.
  - Atualizar receitas.
  - Excluir receitas.

- **Despesas:**
  - Cadastrar despesas.
  - Listar despesas.
  - Atualizar despesas.
  - Excluir despesas.

- **Transações:**
  - Listar todas as transações.
  - Consultar uma transação específica.
  - Consultar o saldo financeiro.

## Tecnologias utilizadas

- Python
- SQLite

## Como executar o projeto

1. Instale o Python em seu computador.
2. Faça o download ou clone este repositório.
3. Abra a pasta do projeto no terminal.
4. Execute o seguinte comando:

```bash
python main.py
```

5. O menu principal será apresentado, permitindo acessar as funcionalidades do sistema.

## Estrutura do projeto

```text
Sistema-de-controle-financeiro/
│
├── Dados/
│
├── funcoes/
│   ├── __init__.py
│   ├── receitas.py
│   ├── despesas.py
│   └── transacoes.py
│
├── testes/
│   ├── __init__.py
│   └── teste.py
│
├── banco.db
├── main.py
├── README.md
└── .gitignore
```

## Banco de dados

O projeto utiliza SQLite para armazenar as informações financeiras. Os dados são organizados em duas tabelas principais:

- **receitas:** armazena as informações das receitas cadastradas.
- **despesas:** armazena as informações das despesas cadastradas.

## Objetivo acadêmico

Este projeto foi desenvolvido como atividade acadêmica, com o propósito de aplicar conhecimentos de programação em Python, manipulação de banco de dados SQLite e desenvolvimento de funcionalidades para gerenciamento financeiro.

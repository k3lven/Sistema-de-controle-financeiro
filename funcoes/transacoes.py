
import sqlite3


def conectar_banco():
    """Conecta ao banco de dados SQLite."""
    conexao = sqlite3.connect("banco.db")
    return conexao


# 1 - LISTAR TODAS AS TRANSAÇÕES
def listar_transacoes():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, descricao, valor, data, categoria, 'Receita' AS tipo
        FROM receitas

        UNION ALL

        SELECT id, descricao, valor, data, categoria, 'Despesa' AS tipo
        FROM despesas

        ORDER BY data;
    """)

    transacoes = cursor.fetchall()

    conexao.close()

    if not transacoes:
        print("\nNenhuma transação cadastrada.")
        return

    print("\n========== TODAS AS TRANSAÇÕES ==========")

    for transacao in transacoes:
        id, descricao, valor, data, categoria, tipo = transacao

        print("----------------------------------------")
        print(f"ID: {id}")
        print(f"Descrição: {descricao}")
        print(f"Valor: R$ {valor:.2f}")
        print(f"Data: {data}")
        print(f"Categoria: {categoria}")
        print(f"Tipo: {tipo}")

    print("----------------------------------------")


# 2 - CONSULTAR UMA TRANSAÇÃO ESPECÍFICA
def consultar_transacao():

    print("\n========== CONSULTAR TRANSAÇÃO ==========")
    print("1 - Consultar receita")
    print("2 - Consultar despesa")

    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        tabela = "receitas"
        tipo = "Receita"

    elif opcao == '2':
        tabela = "despesas"
        tipo = "Despesa"

    else:
        print("\nOpção inválida!")
        return

    try:
        id_transacao = int(input("Informe o ID da transação: "))
    except ValueError:
        print("\nID inválido! Digite um número inteiro.")
        return

    conexao = conectar_banco()
    cursor = conexao.cursor()

    # A tabela é escolhida a partir das opções fixas acima.
    cursor.execute(
        f"SELECT id, descricao, valor, data, categoria FROM {tabela} WHERE id = ?",
        (id_transacao,)
    )

    transacao = cursor.fetchone()

    conexao.close()

    if transacao is None:
        print(f"\n{tipo} com ID {id_transacao} não encontrada.")
        return

    id, descricao, valor, data, categoria = transacao

    print("\n========== TRANSAÇÃO ENCONTRADA ==========")
    print(f"ID: {id}")
    print(f"Descrição: {descricao}")
    print(f"Valor: R$ {valor:.2f}")
    print(f"Data: {data}")
    print(f"Categoria: {categoria}")
    print(f"Tipo: {tipo}")


# 3 - CONSULTAR SALDO
def consultar_saldo():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    # Soma todas as receitas.
    cursor.execute("SELECT SUM(valor) FROM receitas")
    total_receitas = cursor.fetchone()[0]

    # Soma todas as despesas.
    cursor.execute("SELECT SUM(valor) FROM despesas")
    total_despesas = cursor.fetchone()[0]

    conexao.close()

    # Caso não existam registros, considera o valor como zero.
    if total_receitas is None:
        total_receitas = 0

    if total_despesas is None:
        total_despesas = 0

    saldo = total_receitas - total_despesas

    print("\n========== SALDO FINANCEIRO ==========")
    print(f"Total de receitas: R$ {total_receitas:.2f}")
    print(f"Total de despesas: R$ {total_despesas:.2f}")
    print("--------------------------------------")
    print(f"Saldo atual: R$ {saldo:.2f}")
    print("======================================")

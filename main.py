"""Finance Manager: cadastro e consulta de transações no terminal."""

from math import isfinite

from transacoes import calcular_saldo


def ler_valor():
    """Lê um valor positivo. Retorna None quando a entrada é inválida."""
    texto = input("Valor (ex.: 25,50): ").strip().replace(",", ".")
    try:
        valor = float(texto)
    except ValueError:
        print("Digite um valor numérico.")
        return None

    if not isfinite(valor) or valor <= 0:
        print("O valor deve ser maior que zero.")
        return None

    return valor


def cadastrar_transacao(transacoes, tipo):
    """Adiciona uma receita ou despesa à lista."""
    descricao = input("Descrição: ").strip()
    if not descricao:
        print("Informe uma descrição.")
        return

    categoria = input("Categoria: ").strip()
    valor = ler_valor()
    if valor is None:
        return

    transacao = {
        "id": len(transacoes) + 1,
        "descricao": descricao,
        "categoria": categoria,
        "valor": valor,
        "tipo": tipo,
    }
    transacoes.append(transacao)
    print(f"{tipo.capitalize()} cadastrada.")


def listar_transacoes(transacoes):
    if not transacoes:
        print("Nenhuma transação cadastrada.")
        return

    for transacao in transacoes:
        categoria = transacao["categoria"] or "Sem categoria"
        print(
            f'{transacao["id"]}. {transacao["descricao"]} '
            f'[{transacao["tipo"]}] | {categoria} | R$ {transacao["valor"]:.2f}'
        )


def mostrar_saldo(transacoes):
    receitas, despesas, saldo = calcular_saldo(transacoes)
    print(f"Receitas: R$ {receitas:.2f}")
    print(f"Despesas: R$ {despesas:.2f}")
    print(f"Saldo: R$ {saldo:.2f}")


def main():
    transacoes = []

    while True:
        print("\nFINANCE MANAGER")
        print("1. Cadastrar receita")
        print("2. Cadastrar despesa")
        print("3. Listar transações")
        print("4. Consultar saldo")
        print("0. Sair")
        opcao = input("Selecione uma opção: ").strip()

        if opcao == "1":
            cadastrar_transacao(transacoes, "receita")
        elif opcao == "2":
            cadastrar_transacao(transacoes, "despesa")
        elif opcao == "3":
            listar_transacoes(transacoes)
        elif opcao == "4":
            mostrar_saldo(transacoes)
        elif opcao == "0":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()

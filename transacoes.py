"""Regras de negócio das transações do Finance Manager."""


def calcular_saldo(transacoes):
    """Retorna os totais de receitas, despesas e o saldo, nessa ordem."""
    # Os acumuladores ficam fora do for para não zerarem a cada volta.
    total_receitas = 0.0
    total_despesas = 0.0

    for transacao in transacoes:
        if transacao["tipo"] == "receita":
            total_receitas += transacao["valor"]
        elif transacao["tipo"] == "despesa":
            total_despesas += transacao["valor"]

    return total_receitas, total_despesas, total_receitas - total_despesas

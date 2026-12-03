# Finance Manager

Finance Manager is a Python command-line app for recording income and expenses and checking your balance. The prompts are in Brazilian Portuguese, and amounts are displayed in Brazilian reais (R$).

## Run locally

Install Python 3, then clone the repository and run the app:

```sh
git clone https://github.com/leonardo-h-oliveira/Finance-Manager.git
cd Finance-Manager
python main.py
```

The app uses the Python standard library, so there are no packages to install.

## Example session

Use these fictional transactions to try the menu:

| Menu option | Description | Category | Amount to enter |
| --- | --- | --- | --- |
| `1` — Record income | Freelance payment | Work | `1500.00` |
| `2` — Record expense | Groceries | Food | `125,50` |

Choose `3` to list both transactions or `4` to see the balance:

```text
Receitas: R$ 1500.00
Despesas: R$ 125.50
Saldo: R$ 1374.50
```

Enter a description and a positive amount for each transaction. Categories are optional, and amounts accept a comma or a period as the decimal separator. Choose `0` to exit. Transactions are kept in memory for the current session and are cleared when the app closes.

## Project structure

- `main.py` implements the menu, validates input, and displays transactions and balances.
- `transacoes.py` calculates total income, total expenses, and the net balance.

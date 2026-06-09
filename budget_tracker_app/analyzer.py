from collections import defaultdict

from models import Transaction


class BudgetAnalyzer:
    def __init__(self, transactions: list[Transaction]) -> None:
        self.transactions = transactions

    def total_income(self) -> float:
        return sum(t.amount for t in self.transactions if t.amount > 0)

    def total_expenses(self) -> float:
        return abs(sum(t.amount for t in self.transactions if t.amount < 0))

    def balance(self) -> float:
        return self.total_income() - self.total_expenses()

    def expenses_by_category(self) -> dict[str, float]:
        result: dict[str, float] = defaultdict(float)
        for transaction in self.transactions:
            if transaction.amount < 0:
                result[transaction.category] += abs(transaction.amount)
        return dict(sorted(result.items(), key=lambda item: item[1], reverse=True))

    def summary_lines(self) -> list[str]:
        return [
            f"Totale inkomsten: €{self.total_income():.2f}",
            f"Totale uitgaven: €{self.total_expenses():.2f}",
            f"Saldo: €{self.balance():.2f}",
        ]

from pathlib import Path

import matplotlib.pyplot as plt

from analyzer import BudgetAnalyzer


def create_expense_chart(analyzer: BudgetAnalyzer, output_file: str = "output/expenses.png") -> Path:
    categories = analyzer.expenses_by_category()
    if not categories:
        raise ValueError("Geen uitgaven beschikbaar om te visualiseren.")

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 5))
    plt.bar(categories.keys(), categories.values())
    plt.title("Uitgaven per categorie")
    plt.xlabel("Categorie")
    plt.ylabel("Bedrag in euro")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    return output_path

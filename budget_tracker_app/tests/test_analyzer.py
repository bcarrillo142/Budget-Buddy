from analyzer import BudgetAnalyzer
from models import Transaction


def test_balance_calculates_income_minus_expenses():
    transactions = [
        Transaction("2026-06-01", "Werk", "Salaris", 1200),
        Transaction("2026-06-02", "Eten", "Lunch", -12.50),
        Transaction("2026-06-03", "School", "Boek", -35),
    ]
    analyzer = BudgetAnalyzer(transactions)
    assert analyzer.total_income() == 1200
    assert analyzer.total_expenses() == 47.50
    assert analyzer.balance() == 1152.50


def test_expenses_group_by_category():
    transactions = [
        Transaction("2026-06-01", "Eten", "Lunch", -10),
        Transaction("2026-06-02", "Eten", "Avondeten", -15),
        Transaction("2026-06-03", "Reizen", "Bus", -5),
    ]
    analyzer = BudgetAnalyzer(transactions)
    assert analyzer.expenses_by_category()["Eten"] == 25
    assert analyzer.expenses_by_category()["Reizen"] == 5

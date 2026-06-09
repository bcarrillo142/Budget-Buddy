import pytest

from models import Transaction


def test_transaction_rejects_wrong_date_format():
    with pytest.raises(ValueError):
        Transaction("01-06-2026", "Eten", "Lunch", -10)


def test_transaction_type_returns_expense_or_income():
    assert Transaction("2026-06-01", "Werk", "Salaris", 100).type == "inkomst"
    assert Transaction("2026-06-01", "Eten", "Lunch", -10).type == "uitgave"

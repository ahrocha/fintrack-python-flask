from datetime import date

import pytest

from app.models import TransactionType
from app.validators.transaction_validator import validate_transaction_data


def test_valid_expense_transaction(app):
    with app.app_context():
        data = {
            "amount": -100.0,
            "type": "expenses",
            "account_id": 1,
            "description": "Lunch",
            "date": "2024-05-30",
        }
        result = validate_transaction_data(data)
        assert result["amount"] == -100.0
        assert result["type"] == TransactionType.EXPENSES
        assert result["date"].isoformat() == "2024-05-30"


def test_valid_income_transaction_without_description_and_date(app, monkeypatch):
    with app.app_context():
        monkeypatch.setattr("app.validators.transaction_validator.date", date)
        today = date.today().isoformat()

        data = {
            "amount": 1500.0,
            "type": "incomes",
            "account_id": 2,
        }
        result = validate_transaction_data(data)
        assert result["amount"] == 1500.0
        assert result["type"] == TransactionType.INCOMES
        assert result["description"] is None
        assert result["date"].isoformat() == today


@pytest.mark.parametrize(
    "amount,type",
    [
        (0, "incomes"),
        (0, "expenses"),
        (0, "refunds"),
    ],
)
def test_amount_zero(amount, type):
    data = {
        "amount": amount,
        "type": type,
        "account_id": 1,
    }
    with pytest.raises(Exception) as exc:
        validate_transaction_data(data)
    assert "cannot be zero" in str(exc.value)


def test_expense_with_positive_amount(app):
    with app.app_context():
        data = {
            "amount": 100.0,
            "type": "expenses",
            "account_id": 1,
        }
        with pytest.raises(Exception) as exc:
            validate_transaction_data(data)
        assert "must have a negative amount" in str(exc.value)


def test_income_with_negative_amount(app):
    with app.app_context():
        data = {
            "amount": -500.0,
            "type": "incomes",
            "account_id": 1,
        }
        with pytest.raises(Exception) as exc:
            validate_transaction_data(data)
        assert "must have a positive amount" in str(exc.value)


def test_missing_required_fields():
    data = {"description": "something"}
    with pytest.raises(Exception) as exc:
        validate_transaction_data(data)
    assert "required" in str(exc.value)


def test_invalid_type_value():
    data = {
        "amount": 100.0,
        "type": "invalid_type",
        "account_id": 1,
    }
    with pytest.raises(Exception) as exc:
        validate_transaction_data(data)
    assert "Invalid transaction type" in str(exc.value)

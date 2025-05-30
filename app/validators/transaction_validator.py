from datetime import date

from flask import abort

from ..models import Account, TransactionType


def validate_transaction_data(data):
    required_fields = ["amount", "type", "account_id"]
    for field in required_fields:
        if field not in data:
            abort(400, description=f"Field '{field}' is required.")

    try:
        amount = float(data["amount"])
    except ValueError:
        abort(400, description="Field 'amount' must be a valid number.")

    if amount == 0:
        abort(400, description="Field 'amount' cannot be zero.")

    try:
        transaction_type = TransactionType(data["type"])
    except ValueError:
        abort(400, description=f"Invalid transaction type: {data['type']}")

    account = Account.query.get(data["account_id"])
    if not account:
        abort(400, description="Account not found.")

    if transaction_type == TransactionType.EXPENSES and amount >= 0:
        abort(400, description="Expenses must have a negative amount.")
    elif transaction_type in (TransactionType.INCOMES, TransactionType.REFUNDS) and amount <= 0:
        abort(400, description="Incomes and refunds must have a positive amount.")

    tx_date = data.get("date")
    try:
        date_obj = date.fromisoformat(tx_date) if tx_date else date.today()
    except ValueError:
        abort(400, description="Invalid date format. Use YYYY-MM-DD.")

    return {
        "description": data.get("description"),
        "amount": amount,
        "type": transaction_type,
        "account_id": account.id,
        "date": date_obj,
    }

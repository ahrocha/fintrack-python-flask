from datetime import date

from flask import Blueprint, abort, jsonify, request

from .. import db
from ..logging_config import logger
from ..models import Account, Transaction, TransactionType

transaction_bp = Blueprint("transaction_bp", __name__, url_prefix="/api/transactions")


@transaction_bp.route("/", methods=["GET"])
def get_transactions():
    transactions = Transaction.query.all()
    return jsonify([t.to_dict() for t in transactions])


@transaction_bp.route("/", methods=["POST"])
def create_transaction():
    data = request.get_json()

    required_fields = {"amount", "type", "account_id"}
    if not data or not required_fields.issubset(data):
        abort(400, description="Fields 'amount', 'type', and 'account_id' are required.")

    try:
        amount = float(data["amount"])
    except ValueError:
        abort(400, description="Field 'amount' must be a valid number.")

    if amount == 0:
        abort(400, description="Amount must not be zero.")

    try:
        tx_type = TransactionType(data["type"])
    except ValueError:
        abort(400, description="Invalid transaction type.")

    if tx_type == TransactionType.EXPENSES and amount >= 0:
        abort(400, description="Amount must be negative for expenses.")
    elif tx_type in {TransactionType.INCOMES, TransactionType.REFUNDS} and amount <= 0:
        abort(400, description="Amount must be positive for incomes and refunds.")

    account = Account.query.get(data["account_id"])
    if not account:
        abort(400, description="Account not found.")

    tx_date = data.get("date")
    try:
        date_obj = date.fromisoformat(tx_date) if tx_date else date.today()
    except ValueError:
        abort(400, description="Invalid date format. Use YYYY-MM-DD.")

    transaction = Transaction(
        description=data.get("description"),
        amount=amount,
        type=tx_type,
        date=date_obj,
        account_id=data["account_id"],
    )

    db.session.add(transaction)
    db.session.commit()

    logger.info("Transaction created: %s", transaction.to_dict())

    return jsonify(transaction.to_dict()), 201

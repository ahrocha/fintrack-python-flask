from flask import Blueprint, abort, jsonify, request

from .. import db
from ..models import Transaction

transaction_bp = Blueprint("transaction_bp", __name__, url_prefix="/api/transactions")


@transaction_bp.route("/", methods=["GET"])
def get_transactions():
    transactions = Transaction.query.all()
    return jsonify([t.to_dict() for t in transactions])


@transaction_bp.route("/", methods=["POST"])
def create_transaction():
    data = request.get_json()

    if not data or "description" not in data or "amount" not in data or "account_id" not in data:
        abort(400, description="Fields 'description', 'amount' and 'account_id' are required.")

    try:
        amount = float(data["amount"])
    except ValueError:
        abort(400, description="Field 'amount' must be a valid number.")

    transaction = Transaction(
        description=data["description"], amount=amount, account_id=data["account_id"]
    )

    db.session.add(transaction)
    db.session.commit()

    return jsonify(transaction.to_dict()), 201

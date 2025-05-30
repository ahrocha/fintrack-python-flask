from flask import Blueprint, jsonify, request

from .. import db
from ..logging_config import logger
from ..models import Transaction
from ..validators.transaction_validator import validate_transaction_data

transaction_bp = Blueprint("transaction_bp", __name__, url_prefix="/api/transactions")


@transaction_bp.route("/", methods=["GET"])
def get_transactions():
    transactions = Transaction.query.all()
    return jsonify([t.to_dict() for t in transactions])


@transaction_bp.route("/", methods=["POST"])
def create_transaction():
    data = request.get_json()
    validated = validate_transaction_data(data)

    transaction = Transaction(
        description=validated["description"],
        amount=validated["amount"],
        type=validated["type"],
        date=validated["date"],
        account_id=validated["account_id"],
    )

    db.session.add(transaction)
    db.session.commit()

    logger.info(f"Transaction created: {transaction.to_dict()}")

    return jsonify(transaction.to_dict()), 201

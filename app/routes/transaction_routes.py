from flask import Blueprint, abort, jsonify, request

from ..models import Transaction
from ..services.transaction_service import create_transaction
from ..validators.transaction_validator import validate_transaction_data

transaction_bp = Blueprint("transaction_bp", __name__, url_prefix="/api/transactions")


@transaction_bp.route("/", methods=["GET"])
def get_transactions():
    transactions = Transaction.query.all()
    return jsonify([t.to_dict() for t in transactions])


@transaction_bp.route("/", methods=["POST"])
def post_transaction():
    data = request.get_json()

    if not data:
        abort(400, description="Missing JSON payload.")

    validated_data = validate_transaction_data(data)
    transaction = create_transaction(validated_data)

    return jsonify(transaction.to_dict()), 201

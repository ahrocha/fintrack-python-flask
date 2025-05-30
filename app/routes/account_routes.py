from flask import Blueprint, abort, jsonify, request

from ..models import Account
from ..services.account_service import get_account_balance
from ..services.transaction_service import fetch_account_transactions

account_bp = Blueprint("account_bp", __name__, url_prefix="/api/accounts")


@account_bp.route("/", methods=["GET"])
def get_accounts():
    accounts = Account.query.all()
    return jsonify([a.to_dict() for a in accounts])


@account_bp.route("/<int:account_id>/transactions", methods=["GET"])
@account_bp.route("/<int:account_id>/transactions", methods=["GET"])
def get_account_transactions(account_id):
    account = Account.query.get(account_id)
    if not account:
        abort(404, description="Account not found.")

    try:
        page = int(request.args.get("page", 1))
        page_size = int(request.args.get("page_size", 10))
    except ValueError:
        abort(400, description="Invalid 'page' or 'page_size' value.")

    tx_type = request.args.get("type")
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")

    try:
        result = fetch_account_transactions(
            account_id=account.id,
            page=page,
            page_size=page_size,
            tx_type=tx_type,
            start_date=start_date,
            end_date=end_date,
        )
    except ValueError as e:
        abort(400, description=str(e))

    return jsonify(result)


@account_bp.route("/<int:account_id>/dashboard", methods=["GET"])
def account_dashboard(account_id):
    account = Account.query.get(account_id)
    if not account:
        abort(404, description="Account not found.")

    balance = get_account_balance(account_id)

    return jsonify(
        {
            "id": account.id,
            "name": account.name,
            "email": account.email,
            "balance": round(balance, 2),
        }
    )

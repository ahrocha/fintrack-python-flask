from datetime import datetime

from flask import Blueprint, abort, jsonify, request

from ..models import Account, Transaction

account_bp = Blueprint("account_bp", __name__, url_prefix="/api/accounts")


@account_bp.route("/", methods=["GET"])
def get_accounts():
    accounts = Account.query.all()
    return jsonify([a.to_dict() for a in accounts])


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

    query = Transaction.query.filter_by(account_id=account.id)

    tx_type = request.args.get("type")
    if tx_type:
        if tx_type not in ("incomes", "expenses", "refunds"):
            abort(400, description="Invalid transaction type.")
        query = query.filter_by(type=tx_type)

    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")
    date_format = "%Y-%m-%d"

    if start_date:
        try:
            start = datetime.strptime(start_date, date_format).date()
            query = query.filter(Transaction.date >= start)
        except ValueError:
            abort(400, description="Invalid 'start_date' format. Use YYYY-MM-DD.")

    if end_date:
        try:
            end = datetime.strptime(end_date, date_format).date()
            query = query.filter(Transaction.date <= end)
        except ValueError:
            abort(400, description="Invalid 'end_date' format. Use YYYY-MM-DD.")

    total = query.count()
    transactions = (
        query.order_by(Transaction.date.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return jsonify(
        {
            "page": page,
            "page_size": page_size,
            "total": total,
            "transactions": [t.to_dict() for t in transactions],
        }
    )

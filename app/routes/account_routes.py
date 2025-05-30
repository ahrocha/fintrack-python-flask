from flask import Blueprint, jsonify

from ..models import Account

account_bp = Blueprint("account_bp", __name__, url_prefix="/api/accounts")


@account_bp.route("/", methods=["GET"])
def get_accounts():
    accounts = Account.query.all()
    return jsonify([a.to_dict() for a in accounts])

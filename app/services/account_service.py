from sqlalchemy import func

from ..models import Transaction, db


def get_account_balance(account_id: int) -> float:
    balance = (
        db.session.query(func.coalesce(func.sum(Transaction.amount), 0))
        .filter(Transaction.account_id == account_id)
        .scalar()
    )
    return round(balance, 2)

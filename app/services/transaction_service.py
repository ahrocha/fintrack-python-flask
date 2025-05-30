from datetime import datetime

from sqlalchemy.orm import Query

from ..models import Transaction, TransactionType, db


def create_transaction(validated_data: dict) -> Transaction:
    transaction = Transaction(**validated_data)
    db.session.add(transaction)
    db.session.commit()
    return transaction


def fetch_account_transactions(
    account_id, page=1, page_size=10, tx_type=None, start_date=None, end_date=None
):
    query: Query = Transaction.query.filter_by(account_id=account_id)

    if tx_type:
        try:
            tx_enum = TransactionType(tx_type)
            query = query.filter(Transaction.type == tx_enum)
        except ValueError:
            raise ValueError("Invalid transaction type.")

    date_format = "%Y-%m-%d"

    if start_date:
        try:
            start = datetime.strptime(start_date, date_format).date()
            query = query.filter(Transaction.date >= start)
        except ValueError:
            raise ValueError("Invalid 'start_date' format. Use YYYY-MM-DD.")

    if end_date:
        try:
            end = datetime.strptime(end_date, date_format).date()
            query = query.filter(Transaction.date <= end)
        except ValueError:
            raise ValueError("Invalid 'end_date' format. Use YYYY-MM-DD.")

    total = query.count()
    transactions = (
        query.order_by(Transaction.date.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return {
        "page": page,
        "page_size": page_size,
        "total": total,
        "transactions": [t.to_dict() for t in transactions],
    }

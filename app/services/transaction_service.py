from ..models import Transaction, db


def create_transaction(validated_data: dict) -> Transaction:
    transaction = Transaction(**validated_data)
    db.session.add(transaction)
    db.session.commit()
    return transaction

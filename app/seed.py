from .logging_config import logger
from .models import Account, Transaction, db


def seed_data():
    if Account.query.count() == 0:
        ronaldo = Account(name="Ronaldo Nazário", email="ronaldo@example.com")
        kahn = Account(name="Oliver Kahn", email="kahn@example.com")
        db.session.add_all([ronaldo, kahn])
        db.session.commit()

        transactions = [
            Transaction(description="Grocery shopping", amount=-120.45, account_id=ronaldo.id),
            Transaction(description="Monthly salary", amount=3500.00, account_id=ronaldo.id),
            Transaction(description="Rent payment", amount=-1800.00, account_id=ronaldo.id),
            Transaction(description="Online sale", amount=150.75, account_id=ronaldo.id),
            Transaction(description="Sports gear", amount=-300.00, account_id=kahn.id),
            Transaction(
                description="Goalkeeper coaching session", amount=200.00, account_id=kahn.id
            ),
        ]
        db.session.add_all(transactions)
        db.session.commit()
        logger.info("Seed data inserted successfully.")

from datetime import date

from .logging_config import logger
from .models import Account, Transaction, TransactionType, db


def seed_data():
    if Account.query.count() == 0:
        ronaldo = Account(name="Ronaldo Nazário", email="ronaldo@andreyrocha.com")
        kahn = Account(name="Oliver Kahn", email="kahn@andreyrocha.com")
        db.session.add_all([ronaldo, kahn])
        db.session.commit()

        transactions = [
            Transaction(
                description="Grocery shopping",
                amount=-120.45,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 1),
                account_id=ronaldo.id,
            ),
            Transaction(
                description="Monthly salary",
                amount=3500.00,
                type=TransactionType.INCOMES,
                date=date(2024, 5, 2),
                account_id=ronaldo.id,
            ),
            Transaction(
                description="Rent payment",
                amount=-1800.00,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 3),
                account_id=ronaldo.id,
            ),
            Transaction(
                description="Online sale refund",
                amount=150.75,
                type=TransactionType.REFUNDS,
                date=date(2024, 5, 4),
                account_id=ronaldo.id,
            ),
            Transaction(
                description="Sports gear",
                amount=-300.00,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 5),
                account_id=kahn.id,
            ),
            Transaction(
                description="Goalkeeper coaching session",
                amount=200.00,
                type=TransactionType.INCOMES,
                date=date(2024, 5, 6),
                account_id=kahn.id,
            ),
        ]
        db.session.add_all(transactions)
        db.session.commit()
        logger.info("Seed data inserted successfully.")

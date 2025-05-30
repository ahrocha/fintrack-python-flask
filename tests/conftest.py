from datetime import date

import pytest

from app import create_app, db
from app.models import Account, Transaction, TransactionType


@pytest.fixture
def app():
    app = create_app()
    app.config.update({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"})

    with app.app_context():
        db.drop_all()
        db.create_all()

        # Create accounts
        a1 = Account(name="Alice", email="alice@andreyrocha.com")
        a2 = Account(name="Bob", email="bob@andreyrocha.com")
        a3 = Account(name="Charlie", email="charlie@andreyrocha.com")
        db.session.add_all([a1, a2, a3])
        db.session.commit()

        # Store account IDs in app config for easy access in tests
        app.config["ACCOUNT_IDS"] = {
            "alice": a1.id,
            "bob": a2.id,
            "charlie": a3.id,
        }

        # Create transactions
        transactions = [
            # Alice (id=1)
            Transaction(
                description="Salary",
                amount=3000.00,
                type=TransactionType.INCOMES,
                date=date(2024, 5, 1),
                account_id=a1.id,
            ),
            Transaction(
                description="Rent",
                amount=-1200.00,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 2),
                account_id=a1.id,
            ),
            Transaction(
                description="Groceries",
                amount=-350.75,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 3),
                account_id=a1.id,
            ),
            Transaction(
                description="Refund - overcharge",
                amount=150.00,
                type=TransactionType.REFUNDS,
                date=date(2024, 5, 5),
                account_id=a1.id,
            ),
            Transaction(
                description="Side job",
                amount=500.00,
                type=TransactionType.INCOMES,
                date=date(2024, 5, 8),
                account_id=a1.id,
            ),
            Transaction(
                description="Gym",
                amount=-90.00,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 9),
                account_id=a1.id,
            ),
            # Bob (id=2)
            Transaction(
                description="Consulting",
                amount=2000.00,
                type=TransactionType.INCOMES,
                date=date(2024, 5, 1),
                account_id=a2.id,
            ),
            Transaction(
                description="Tech gadgets",
                amount=-800.00,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 2),
                account_id=a2.id,
            ),
            Transaction(
                description="Refund - mouse",
                amount=100.00,
                type=TransactionType.REFUNDS,
                date=date(2024, 5, 3),
                account_id=a2.id,
            ),
            # Charlie (id=3)
            Transaction(
                description="Freelance",
                amount=1200.00,
                type=TransactionType.INCOMES,
                date=date(2024, 5, 4),
                account_id=a3.id,
            ),
            Transaction(
                description="Books",
                amount=-200.00,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 5),
                account_id=a3.id,
            ),
            Transaction(
                description="Refund - Free Market",
                amount=80.00,
                type=TransactionType.REFUNDS,
                date=date(2024, 5, 6),
                account_id=a3.id,
            ),
            Transaction(
                description="Bike repair",
                amount=-180.00,
                type=TransactionType.EXPENSES,
                date=date(2024, 5, 7),
                account_id=a3.id,
            ),
        ]

        db.session.add_all(transactions)
        db.session.commit()

    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def account_ids(app):
    return app.config["ACCOUNT_IDS"]

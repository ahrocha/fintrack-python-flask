import enum

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Enum

db = SQLAlchemy()


class Account(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)

    transactions = db.relationship("Transaction", backref="account", lazy=True)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}


class TransactionType(enum.Enum):
    INCOMES = "incomes"
    REFUNDS = "refunds"
    EXPENSES = "expenses"


class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(120), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    account_id = db.Column(db.Integer, db.ForeignKey("account.id"), nullable=False)
    date = db.Column(db.Date, nullable=False)
    type = db.Column(Enum(TransactionType, name="transaction_type"), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "amount": self.amount,
            "account_id": self.account_id,
            "type": self.type.value,
            "date": self.date.isoformat(),
        }

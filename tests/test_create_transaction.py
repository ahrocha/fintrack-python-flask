def test_create_valid_income(client, account_ids):
    payload = {
        "amount": 1000.0,
        "type": "incomes",
        "account_id": account_ids["alice"],
        "description": "Salary",
    }
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data["amount"] == 1000.0
    assert data["type"] == "incomes"


def test_create_valid_expense(client, account_ids):
    payload = {
        "amount": -200.0,
        "type": "expenses",
        "account_id": account_ids["alice"],
        "description": "Groceries",
    }
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data["amount"] == -200.0
    assert data["type"] == "expenses"


def test_missing_required_fields(client):
    response = client.post("/api/transactions/", json={"amount": 100})
    assert response.status_code == 400
    assert "required" in response.get_data(as_text=True).lower()


def test_zero_amount(client, account_ids):
    payload = {
        "amount": 0,
        "type": "incomes",
        "account_id": account_ids["alice"],
    }
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 400
    assert "zero" in response.get_data(as_text=True).lower()


def test_expense_with_positive_amount(client, account_ids):
    payload = {
        "amount": 100,
        "type": "expenses",
        "account_id": account_ids["alice"],
    }
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 400
    assert "negative" in response.get_data(as_text=True).lower()


def test_income_with_negative_amount(client, account_ids):
    payload = {
        "amount": -500,
        "type": "incomes",
        "account_id": account_ids["alice"],
    }
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 400
    assert "positive" in response.get_data(as_text=True).lower()


def test_invalid_transaction_type(client, account_ids):
    payload = {
        "amount": 100,
        "type": "invalid_type",
        "account_id": account_ids["alice"],
    }
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 400
    assert "invalid transaction type" in response.get_data(as_text=True).lower()


def test_invalid_date_format(client, account_ids):
    payload = {
        "amount": 100,
        "type": "incomes",
        "account_id": account_ids["alice"],
        "date": "31-12-2024",
    }
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 400
    assert "invalid date format" in response.get_data(as_text=True).lower()


def test_nonexistent_account(client):
    payload = {"amount": 100, "type": "incomes", "account_id": 999}
    response = client.post("/api/transactions/", json=payload)
    assert response.status_code == 400
    assert "account not found" in response.get_data(as_text=True).lower()

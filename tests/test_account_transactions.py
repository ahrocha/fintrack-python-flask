def test_list_all_transactions(client):
    response = client.get("/api/accounts/1/transactions")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 6
    assert len(data["transactions"]) == 6


def test_filter_by_type(client):
    response = client.get("/api/accounts/1/transactions?type=incomes")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 2
    assert all(t["type"] == "incomes" for t in data["transactions"])


def test_filter_by_date_range(client):
    response = client.get("/api/accounts/1/transactions?start_date=2024-05-02&end_date=2024-05-05")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 3
    assert all("2024-05-02" <= t["date"] <= "2024-05-05" for t in data["transactions"])


def test_account_not_found(client):
    response = client.get("/api/accounts/999/transactions")
    assert response.status_code == 404

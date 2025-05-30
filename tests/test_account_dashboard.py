def test_account_dashboard(client, account_ids):
    response = client.get(f"/api/accounts/{account_ids['alice']}/dashboard")
    assert response.status_code == 200
    data = response.get_json()

    assert data["id"] == account_ids["alice"]
    assert data["name"] == "Alice"
    assert data["email"] == "alice@andreyrocha.com"
    assert isinstance(data["balance"], float)
    assert round(data["balance"], 2) == round(3000 + 500 + 150 - 1200 - 350.75 - 90, 2)


def test_account_dashboard_not_found(client):
    response = client.get("/api/accounts/9999/dashboard")
    assert response.status_code == 404

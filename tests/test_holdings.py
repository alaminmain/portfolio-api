import pytest
from fastapi.testclient import TestClient

from portfolio_api.main import app, holdings, Holding

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_holdings():
    # Reset the holdings list before each test
    holdings.clear()
    holdings.extend([
        Holding(id=1, symbol="AAPL", quantity=10, price=150.0),
        Holding(id=2, symbol="GOOGL", quantity=5, price=2500.0),
    ])

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Portfolio API!"}

def test_list_holdings():
    response = client.get("/holdings")
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_get_holding_found():
    response = client.get("/holdings/1")
    assert response.status_code == 200
    assert response.json()["symbol"] == "AAPL"

def test_get_holding_not_found():
    response = client.get("/holdings/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Holding not found"

def test_create_holding():
    new_holding = {"symbol": "MSFT", "quantity": 15, "price": 300.0}
    response = client.post("/holdings", json=new_holding)
    assert response.status_code == 201
    assert response.json()["symbol"] == "MSFT"
    assert len(holdings) == 3

def test_create_holding_invalid_quantity():
    new_holding = {"symbol": "MSFT", "quantity": -5, "price": 300.0}
    response = client.post("/holdings", json=new_holding)
    assert response.status_code == 422  # Unprocessable Entity

def test_update_holding_found():
    updated_holding = {"symbol": "AAPL", "quantity": 20, "price": 155.0}
    response = client.put("/holdings/1", json=updated_holding)
    assert response.status_code == 200
    assert response.json()["quantity"] == 20

def test_update_holding_not_found():
    updated_holding = {"symbol": "AAPL", "quantity": 20, "price": 155.0}
    response = client.put("/holdings/999", json=updated_holding)
    assert response.status_code == 404
    assert response.json()["detail"] == "Holding not found"

def test_delete_holding_found():
    response = client.delete("/holdings/1")
    assert response.status_code == 204
    assert client.get("/holdings/1").status_code == 404

def test_delete_holding_not_found():
    response = client.delete("/holdings/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Holding not found"

def test_new_id_is_unique_after_deletion():
    # Delete a holding
    client.delete("/holdings/1")
    # Create a new holding
    new_holding = {"symbol": "TSLA", "quantity": 10, "price": 700.0}
    response = client.post("/holdings", json=new_holding)
    ids = [h.id for h in holdings]
    assert len(ids) == len(set(ids)), "IDs are not unique"
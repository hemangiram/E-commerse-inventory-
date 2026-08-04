from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)




#Test create product
def test_create_product():
    response = client.post(
        "/api/inventory",
        json={
            "sku": "PROD-011",
            "name": "laptop",
            "category": "Electronics",
            "price": 30000.40,
            "stock_quantity": 7
        }
    )
    print(response.json())
    assert response.status_code == 200



#Test all get product
def test_get_products():
    response = client.get(
        "/api/inventory"
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)



#Test Product by id get
def test_get_product_by_sku():
    client.post(
        "/api/inventory",
        json={
            "sku": "test_get_001",
            "name": "Mouse",
            "category": "Electronics",
            "price": 500,
            "stock_quantity": 10
        }
    )
    response = client.get(
        "/api/inventory/test_get_001"
    )
    assert response.status_code == 200
    data = response.json()
    assert data["sku"] == "test_get_001"


# Test Update
def test_update_product():
    client.post(
        "/api/inventory",
        json={
            "sku": "test_update_001",
            "name": "Monitor",
            "category": "Electronics",
            "price": 1000.90,
            "stock_quantity": 5
        }
    )
    response = client.put(
        "/api/inventory/test_update_001",
        json={
            "price": 12000.70,
            "stock_quantity": 8
        }
    )
    assert response.status_code == 200



#Test Delete
def test_delete_product():
    client.post(
        "/api/inventory",
        json={
            "sku": "PROD-009",
            "name": "keyboard",
            "category": "Electronics",
            "price": 3000.40,
            "stock_quantity": 3
        }
    )
    response = client.delete(
        "/api/inventory/test_delete_001"
    )
    assert response.status_code == 200
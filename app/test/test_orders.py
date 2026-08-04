from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


# Test create order
def test_create_order():
    response = client.post(
        "/api/orders",
        json={
            "customer_name": "agc123",
            "customer_email":"agc@gmail.com",
            "customer_phone":"8978915565",
            "address_line1":"Block A 54, ... aeparment",
            "address_line2":"amd.guj,ind",
            "city":"Ahemdabad",
            "state":"Gujrat",
            "country":"India",
            "items": [
                {
                    "sku": "test_update_001",
                    "quantity": 1
                }
            ]
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["customer_name"] == "agc123"
    assert data["status"] == "PENDING"




#Test get order
def test_get_order():
    response = client.get(
        "/api/orders/2"
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1



# Unknown SKU should return 400
def test_order_invalid_product():
    response = client.post(
        "/api/orders",
        json={
            "customer_name":"agc123",
            "items":[
                {
                    "sku":"INVALID",
                    "quantity":1
                }
            ]
        }
    )
    assert response.status_code == 400
    assert (
        "not found"
        in response.json()["detail"]
    )




#Test Insufficient Stock
def test_order_insufficient_stock():
    response = client.post(
        "/api/orders",
        json={
            "customer_name":"agc123",
            "items":[
                {
                    "sku":"PROD-002",
                    "quantity":100
                }
            ]
        }
    )
    assert response.status_code == 400
    assert (
        "Insufficient stock"
        in response.json()["detail"]
    )




#Test order discount 
def test_order_discount():
    response = client.post(
        "/api/orders",
        json={
            "customer_name":"agc123",
            "items":[
                {
                    "sku":"PROD-002",
                    "quantity":1
                }
            ]
        }
    )
    assert response.status_code == 201
    data=response.json()
    assert data["discount"] > 0




#Test cancel order
def test_cancel_order():
    response = client.post(
        "/api/orders/1/cancel"
    )
    assert response.status_code == 2000
    data=response.json()
    assert (
        data["status"]
        ==
        "CANCELLED"
    )
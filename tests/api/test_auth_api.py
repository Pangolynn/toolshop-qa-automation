#[https://api.practicesoftwaretesting.com]
#(https://api.practicesoftwaretesting.com)

import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

def test_get_products_returns_200():
    """Verify the public products endpoint is live & returns a list of items"""
    response = requests.get((f"{BASE_URL}/products"))

    assert response.status_code == 200
    body = response.json()
    assert "data" in body
    assert len(body["data"]) > 0

def test_invalid_login_returns_401():
    """Verify the auth endpoint rejects bad credentials with 401 Unauthorized"""
    payload = {
        "email": "not-a-real-user@example.com",
        "password": "DefinitelyNotThePW123"
    }
    response = requests.post(f"{BASE_URL}/users/login", json=payload)

    assert response.status_code == 401
    body = response.json()
    assert "error" in body
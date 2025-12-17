from fastapi.testclient import TestClient
from app.main import app
from app.services.auth_service import AuthService

client = TestClient(app)

def test_register_user():
    response = client.post("/api/v1/auth/register", json={
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "testpassword"
    })
    assert response.status_code == 201
    assert "access_token" in response.json()

def test_login_user():
    response = client.post("/api/v1/auth/login", data={
        "username": "testuser",
        "password": "testpassword"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_user_invalid_credentials():
    response = client.post("/api/v1/auth/login", data={
        "username": "wronguser",
        "password": "wrongpassword"
    })
    assert response.status_code == 401

def test_get_user_profile():
    login_response = client.post("/api/v1/auth/login", data={
        "username": "testuser",
        "password": "testpassword"
    })
    access_token = login_response.json()["access_token"]
    response = client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {access_token}"})
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"
from fastapi.testclient import TestClient
from app.main import app
from app.models.user import User
from app.services.user_service import UserService

client = TestClient(app)

def test_create_user():
    response = client.post("/api/v1/users/", json={
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "securepassword"
    })
    assert response.status_code == 201
    assert response.json()["username"] == "testuser"

def test_get_user():
    response = client.get("/api/v1/users/testuser")
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

def test_update_user():
    response = client.put("/api/v1/users/testuser", json={
        "email": "newemail@example.com"
    })
    assert response.status_code == 200
    assert response.json()["email"] == "newemail@example.com"

def test_delete_user():
    response = client.delete("/api/v1/users/testuser")
    assert response.status_code == 204
    response = client.get("/api/v1/users/testuser")
    assert response.status_code == 404
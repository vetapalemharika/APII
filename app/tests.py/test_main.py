from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "User API is healthy"}

def test_create_and_get_user():
    user_data = {
        "name": "Alice",
        "email": "alice@example.com",
        "password": "testpassword123"
    }

    create_response = client.post("/users", json=user_data)
    assert create_response.status_code == 200
    user = create_response.json()
    assert user["name"] == "Alice"
    assert user["email"] == "alice@example.com"
    assert "id" in user

    get_response = client.get(f"/user/{user['id']}")
    assert get_response.status_code == 200
    retrieved_user = get_response.json()
    assert retrieved_user["email"] == "alice@example.com"


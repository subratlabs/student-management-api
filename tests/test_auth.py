from fastapi.testclient import TestClient
import uuid
from datetime import timedelta
from app.core.security import hash_password, create_access_token
from app.models.user import User
from app.dependencies import get_db

from app.main import app

client = TestClient(app)


def test_register_user():
    response = client.post(
        "/auth/register",
        json={
            "email": "newuser_test@example.com",
            "password": "TestPass123!",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "newuser_test@example.com"




def test_register_user():
    email = f"test_{uuid.uuid4().hex}@example.com"

    response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "TestPass123!",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == email




def test_register_duplicate_email():
    email = f"duplicate_{uuid.uuid4().hex}@example.com"

    # First registration
    first_response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "TestPass123!",
        },
    )

    assert first_response.status_code == 201

    # Second registration with the same email
    second_response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "TestPass123!",
        },
    )

    assert second_response.status_code == 409


def test_login_success():
    email = f"login_{uuid.uuid4().hex}@example.com"
    password = "TestPass123!"

    # Register a new user
    register_response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password,
        },
    )

    assert register_response.status_code == 201

    # Login with the same credentials
    login_response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    assert login_response.status_code == 200
    assert "access_token" in login_response.json()
    assert login_response.json()["token_type"] == "bearer"



def test_login_wrong_password():
    email = f"wrongpass_{uuid.uuid4().hex}@example.com"

    # Register a new user
    register_response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "TestPass123!",
        },
    )

    assert register_response.status_code == 201

    # Try logging in with the wrong password
    login_response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "WrongPassword123!",
        },
    )

    assert login_response.status_code == 401



def test_login_unregistered_email():
    email = f"unknown_{uuid.uuid4().hex}@example.com"

    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "TestPass123!",
        },
    )

    assert response.status_code == 401




def test_auth_me_without_token():
    response = client.get("/auth/me")

    assert response.status_code == 401




def test_auth_me_with_invalid_token():
    headers = {
        "Authorization": "Bearer invalid_token_123"
    }

    response = client.get(
        "/auth/me",
        headers=headers,
    )

    assert response.status_code == 401



def test_auth_me_with_expired_token():
    expired_token = create_access_token(
        data={"sub": "1"},
        expires_delta=timedelta(seconds=-1),
    )

    headers = {
        "Authorization": f"Bearer {expired_token}"
    }

    response = client.get(
        "/auth/me",
        headers=headers,
    )

    assert response.status_code == 401



def test_inactive_user():
    email = f"inactive_{uuid.uuid4().hex}@example.com"

    # Create an inactive user directly in the database
    db = next(get_db())

    user = User(
        email=email,
        hashed_password=hash_password("TestPass123!"),
        is_active=False,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    # Generate a valid token for this user
    token = create_access_token(
        data={"sub": str(user.id)}
    )

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        "/auth/me",
        headers=headers,
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Inactive user"

    db.delete(user)
    db.commit()
    db.close()
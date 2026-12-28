
from types import SimpleNamespace

import pytest

from app.main import app
from app.database.connection import get_db
from app.auth import router as auth_router


class FakeQuery:
    def __init__(self, user):
        self.user = user

    def filter(self, *args):
        return self

    def first(self):
        return self.user


class FakeDB:
    def __init__(self):
        self.user = None

    def query(self, model):
        return FakeQuery(self.user)

    def add(self, obj):
        self.added_user = obj

    def commit(self):
        pass

    def refresh(self, obj):
        obj.id = 1


@pytest.fixture
def fake_db(monkeypatch):
    db = FakeDB()

    def override_get_db():
        yield db

    monkeypatch.setitem(app.dependency_overrides, get_db, override_get_db)
    return db


def test_register_user(client, fake_db, monkeypatch):
    monkeypatch.setattr(
        auth_router, "hash_password", lambda password: "hashed-password"
    )

    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 201
    assert response.json()["username"] == "testuser"
    assert response.json()["email"] == "test@example.com"


def test_duplicate_registration(client, fake_db):
    fake_db.user = SimpleNamespace(id=1)

    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 400


def test_login_user(client, fake_db, monkeypatch):
    fake_db.user = SimpleNamespace(
        id=1,
        username="testuser",
        email="test@example.com",
        password_hash="hashed-password"
    )

    monkeypatch.setattr(auth_router, "verify_password", lambda *args: True)
    monkeypatch.setattr(
        auth_router, "create_access_token", lambda data: "test-token"
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "test@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 200
    assert response.json()["access_token"] == "test-token"
    assert response.json()["token_type"] == "bearer"


def test_invalid_login(client, fake_db):
    fake_db.user = None

    response = client.post(
        "/auth/login",
        json={
            "email": "wrong@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401


def test_get_my_profile(client, monkeypatch):
    profile = SimpleNamespace(
        id=1,
        username="testuser",
        email="test@example.com"
    )

    monkeypatch.setitem(
        app.dependency_overrides,
        auth_router.get_current_user,
        lambda: profile
    )

    response = client.get("/auth/me")

    assert response.status_code == 200
    assert response.json()["username"] == "testuser"
    assert response.json()["email"] == "test@example.com"

def test_profile_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_profile_with_invalid_token(client):
    response = client.get(
        "/auth/me",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or expired token"
    
    
def test_register_invalid_email(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "invalid-email",
            "password": "password123"
        }
    )

    assert response.status_code == 422


def test_register_short_password(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "123"
        }
    )

    assert response.status_code == 422


def test_register_short_username(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "ab",
            "email": "test@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 422

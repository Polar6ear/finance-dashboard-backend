import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@pytest.fixture
def test_client():
    return client


@pytest.fixture
def admin_user(test_client):
    test_client.post("/auth/register", json={
        "name": "Admin",
        "email": "admin@test.com",
        "password": "123456",
        "role": "admin"
    })


@pytest.fixture
def analyst_user(test_client):
    test_client.post("/auth/register", json={
        "name": "Analyst",
        "email": "analyst@test.com",
        "password": "123456",
        "role": "analyst"
    })


@pytest.fixture
def admin_token(test_client, admin_user):
    response = test_client.post("/auth/login", data={
        "username": "admin@test.com",
        "password": "123456"
    })
    return response.json()["access_token"]


@pytest.fixture
def analyst_token(test_client, analyst_user):
    response = test_client.post("/auth/login", data={
        "username": "analyst@test.com",
        "password": "123456"
    })
    return response.json()["access_token"]
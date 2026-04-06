def test_login_success(test_client):
    response = test_client.post("/auth/login", data={
        "username": "admin@test.com",
        "password": "123456"
    })

    assert response.status_code == 200
    assert "access_token" in response.json()
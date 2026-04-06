def test_admin_can_create_record(test_client, admin_token):
    response = test_client.post(
        "/records/",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={
            "amount": 5000,
            "type": "income",
            "category": "salary",
            "date": "2026-01-01T00:00:00"
        }
    )

    assert response.status_code == 201
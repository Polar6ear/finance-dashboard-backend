def test_analyst_cannot_create_record(test_client, analyst_token):
    response = test_client.post(
        "/records/",
        headers={"Authorization": f"Bearer {analyst_token}"},
        json={
            "amount": 100,
            "type": "income",
            "category": "salary",
            "date": "2026-01-01T00:00:00"
        }
    )

    assert response.status_code == 403
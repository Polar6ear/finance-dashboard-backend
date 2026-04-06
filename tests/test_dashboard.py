def test_summary_access(test_client, analyst_token):
    response = test_client.get(
        "/dashboard/summary",
        headers={"Authorization": f"Bearer {analyst_token}"}
    )

    assert response.status_code == 200
    assert "total_income" in response.json()
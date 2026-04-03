from app import create_app


def test_health_route():
    app = create_app()
    client = app.test_client()

    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_analyze_empty_message():
    app = create_app()
    client = app.test_client()

    response = client.post("/tickets/analyze", json={"message": "   "})
    assert response.status_code == 400
    assert "error" in response.get_json()
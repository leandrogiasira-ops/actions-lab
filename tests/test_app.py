from app import app

def test_health_endpoint():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_list_appointments():
    client = app.test_client()
    response = client.get("/appointments")
    assert response.status_code == 200
    assert len(response.json) >= 1

def test_missing_appointment_returns_404():
    client = app.test_client()
    response = client.get("/appointments/9999")
    assert response.status_code == 404

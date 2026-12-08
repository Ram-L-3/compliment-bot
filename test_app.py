from app import app, COMPLIMENTS

client = app.test_client()

def test_home_page_loads():
    response = client.get("/")
    assert response.status_code == 200

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_api_returns_a_known_compliment():
    response = client.get("/api/compliment")
    assert response.status_code == 200
    assert response.get_json()["compliment"] in COMPLIMENTS
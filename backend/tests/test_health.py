from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'

def test_demo_courses():
    response = client.get('/api/v1/courses')
    assert response.status_code == 200
    assert response.json()['data'][0]['is_demo'] is True

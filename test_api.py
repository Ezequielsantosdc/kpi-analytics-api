from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'

def test_filter_kpis():
    response = client.get('/api/v1/kpis?status=healthy')
    assert response.status_code == 200
    assert all(item['status'] == 'healthy' for item in response.json())

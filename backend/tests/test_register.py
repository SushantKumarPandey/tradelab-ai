from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_register():
    r = client.post('/auth/register', json={'email': 'demo@test.de', 'password': 'secret123'})
    assert r.status_code in (200, 400)

from fastapi.testclient import TestClient
from app.main import app
import io

client = TestClient(app)



def test_app_boot():
    r = client.get("/docs")
    assert r.status_code == 200




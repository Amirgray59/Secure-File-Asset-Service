
from fastapi.testclient import TestClient
from app.main import app
import io

client = TestClient(app)


def test_problem_details(fake_png):
    response = client.post(
        "/images",
        files={"file": ("bad.txt", io.BytesIO(b"bad"), "text/plain")}
    )

    assert response.status_code == 415
    assert response.json()["type"]



import pytest 

from fastapi.testclient import TestClient
from app.main import app
import io

client = TestClient(app)

def test_upload_success(fake_png):
    response = client.post(
        "/images",
        files={"file": ("image.png", io.BytesIO(fake_png), "image/png")}
    )

    assert response.status_code == 201
    assert "Location" in response.headers


def test_upload_invalid_type():
    response = client.post(
        "/images",
        files={"file": ("test.txt", io.BytesIO(b"hello"), "text/plain")}
    )

    assert response.status_code == 415

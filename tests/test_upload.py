import io

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_upload_success(client, fake_png):
    r = client.post(
        "/images",
        files={"file": ("a.png", io.BytesIO(fake_png), "image/png")}
    )

    assert r.status_code == 201
    assert "Location" in r.headers
    assert r.json()["id"]


def test_upload_invalid_type(client):
    r = client.post(
        "/images",
        files={"file": ("a.txt", io.BytesIO(b"hello"), "text/plain")}
    )

    assert r.status_code == 415


def test_list_images_empty(client):
    r = client.get("/images")
    assert r.status_code == 200


def test_list_images_after_upload(client, fake_png):
    client.post(
        "/images",
        files={"file": ("a.png", io.BytesIO(fake_png), "image/png")}
    )

    r = client.get("/images")
    assert r.status_code == 200

def test_delete_success(client, fake_png):
    up = client.post(
        "/images",
        files={"file": ("a.png", io.BytesIO(fake_png), "image/png")}
    )

    asset_id = up.json()["id"]

    r = client.delete(f"/images/{asset_id}")
    assert r.status_code == 204


def test_delete_not_found(client):
    r = client.delete("/images/ghost-id")
    assert r.status_code == 404

def test_delete_traversal(client):
    r = client.delete("/images/../secret.png")
    assert r.status_code in (404, 422, 500)



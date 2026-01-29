import io
import pytest
from fastapi import UploadFile
from pathlib import Path

@pytest.fixture
def fake_png() -> bytes:
    return (
        b"\x89PNG\r\n\x1a\n"
        b"\x00\x00\x00\rIHDR"
        b"\x00\x00\x00\x01"
        b"\x00\x00\x00\x01"
        b"\x08\x02\x00\x00\x00"
        b"\x90wS\xde"
        b"\x00\x00\x00\x00IEND\xaeB`\x82"
    )


@pytest.fixture
def upload_file(fake_png):
    return UploadFile(
        filename="test.png",
        file=io.BytesIO(fake_png),
    )
    
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def tmp_static_dir(tmp_path, monkeypatch):
    static = tmp_path / "static" / "img"
    static.mkdir(parents=True)

    monkeypatch.setattr(
        "app.assets.service.BASE_DIR",
        static,
    )
    return static

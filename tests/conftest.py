import io
import pytest
from fastapi.testclient import TestClient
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
def isolated_fs(tmp_path, monkeypatch):
    static_img = tmp_path / "static" / "img"
    static_img.mkdir(parents=True)

    monkeypatch.setattr(
        "app.assets.paths.BASE_STATIC_DIR",
        static_img,
    )

    monkeypatch.setattr(
        "app.assets.service.BASE_DIR",
        static_img,
    )

    monkeypatch.setattr(
        "app.assets.metadata.METADATA_PATH",
        static_img / "metadata.json",
    )

    return static_img


@pytest.fixture
def client(isolated_fs):
    from app.main import app
    return TestClient(app)


@pytest.fixture
def upload_file(fake_png):
    return UploadFile(
        filename="test.png",
        file=io.BytesIO(fake_png),
    )

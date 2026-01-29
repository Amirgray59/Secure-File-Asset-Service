import pytest 
from fastapi.testclient import TestClient
from pathlib import Path

from app.main import app 
from app.assets import paths 


@pytest.fixture(autouse=True)
def temp_static_dir(tmp_path, monkeypatch) : 
    static_img = tmp_path / "static" / "img"
    static_img.mkdir(parents=True)

    monkeypatch.setattr(paths, "BASE_STATIC_DIR", static_img)
    yield 

@pytest.fixture(autouse=True)
def isolate_static_dir(tmp_path, monkeypatch):
    """
    Each test gets a clean static directory.
    """
    static_dir = tmp_path / "static" / "img"
    static_dir.mkdir(parents=True)

    monkeypatch.setattr(
        "app.assets.service.BASE_DIR",
        static_dir,
    )

    yield

@pytest.fixture 
def client() : 
    return TestClient(app)

    
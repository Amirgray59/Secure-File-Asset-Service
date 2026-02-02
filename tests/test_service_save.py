import io
import os
import pytest
from fastapi import UploadFile

from app.assets.service import save_image, AssetWriteError
from app.assets.paths import BASE_STATIC_DIR


def test_save_image_success(fake_png):
    file = UploadFile(
        filename="image.png",
        file=io.BytesIO(fake_png),
    )

    saved = save_image(file)

    assert saved.asset_id
    assert saved.relative_path.endswith(".png")
    assert saved.mime == "image/png"
    assert saved.size == len(fake_png)

    final_path = BASE_STATIC_DIR / saved.relative_path
    assert final_path.exists()
    assert final_path.is_file()


def test_save_image_creates_no_tmp_leftovers(fake_png):
    file = UploadFile(
        filename="image.png",
        file=io.BytesIO(fake_png),
    )

    saved = save_image(file)

    tmp_files = list(BASE_STATIC_DIR.glob("*.tmp"))
    assert tmp_files == []


def test_save_image_is_atomic(monkeypatch, fake_png):
    def crash_replace(src, dst):
        raise OSError("crash during replace")

    monkeypatch.setattr("os.replace", crash_replace)

    file = UploadFile(
        filename="image.png",
        file=io.BytesIO(fake_png),
    )

    with pytest.raises(AssetWriteError):
        save_image(file)

    assert not any(p.suffix == ".tmp" for p in BASE_STATIC_DIR.iterdir())



def test_save_image_rejects_path_escape(monkeypatch, fake_png):
    def evil_filename(ext: str) -> str:
        return f"../evil.{ext}"

    monkeypatch.setattr(
        "app.assets.service._generate_filename",
        evil_filename,
    )

    file = UploadFile(
        filename="image.png",
        file=io.BytesIO(fake_png),
    )

    with pytest.raises(AssetWriteError):
        save_image(file)

def test_service_collision(tmp_path):
    from app.assets.service import save_image

    img_dir = tmp_path
    (img_dir / "existing.png").write_bytes(b"data")

    with pytest.raises(Exception):
        save_image(
            file_bytes=b"\x89PNG\r\n\x1a\n123",
            target_dir=img_dir,
            filename="existing.png",
        )

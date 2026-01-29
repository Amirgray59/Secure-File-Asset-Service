import io
import pytest
from fastapi import UploadFile
from pathlib import Path

from app.assets.service import save_image, delete_image, AssetNotFoundError

def test_delete_image_success(fake_png):
    file = UploadFile(
        filename="image.png",
        file=io.BytesIO(fake_png),
    )

    saved = save_image(file)

    from app.assets.service import BASE_DIR
    path = BASE_DIR / saved.relative_path

    assert path.exists()

    delete_image(saved.relative_path)

    assert not path.exists()


def test_delete_image_not_found():
    with pytest.raises(AssetNotFoundError):
        delete_image("does-not-exist.png")



from app.assets.service import AssetWriteError

def test_delete_image_rejects_traversal():
    with pytest.raises(AssetWriteError):
        delete_image("../secret.png")

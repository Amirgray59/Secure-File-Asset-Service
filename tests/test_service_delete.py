import io
import pytest
from fastapi import UploadFile
from pathlib import Path

from app.assets.service import save_image, delete_image, AssetNotFoundError


def test_delete_image_not_found():
    with pytest.raises(AssetNotFoundError):
        delete_image("does-not-exist.png")



from app.assets.service import AssetWriteError

def test_delete_image_rejects_traversal():
    with pytest.raises(AssetWriteError):
        delete_image("../secret.png")

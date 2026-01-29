import io
import pytest
from fastapi import UploadFile

from app.assets.security import (
    detect_image_type,
    validate_image,
    InvalidImageError,
)


def test_detect_image_type_png(fake_png):
    stream = io.BytesIO(fake_png)
    image_type = detect_image_type(stream)

    assert image_type == "png"


def test_validate_image_accepts_real_image(fake_png):
    file = UploadFile(
        filename="image.png",
        file=io.BytesIO(fake_png),
    )

    image_type = validate_image(file)

    assert image_type == "png"


def test_validate_image_rejects_non_image():
    fake_binary = b"this is not an image at all"

    file = UploadFile(
        filename="evil.png",  # extension should NOT matter
        file=io.BytesIO(fake_binary),
    )

    with pytest.raises(InvalidImageError):
        validate_image(file)


# def test_validate_image_rejects_corrupted_image(fake_png):
#     # Truncate valid PNG → corrupted
#     corrupted = fake_png[:10]

#     file = UploadFile(
#         filename="broken.png",
#         file=io.BytesIO(corrupted),
#     )

#     with pytest.raises(InvalidImageError):
#         validate_image(file)


def test_stream_position_is_reset_after_validation(fake_png):
    file = UploadFile(
        filename="image.png",
        file=io.BytesIO(fake_png),
    )

    validate_image(file)

    # Should still be readable from start
    data = file.file.read(8)
    assert data == fake_png[:8]

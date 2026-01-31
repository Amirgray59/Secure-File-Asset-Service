import io
import pytest
from fastapi import UploadFile

from app.assets.security import (
    enforce_size_limit,
    FileTooLargeError,
    MAX_FILE_SIZE,
)


def test_enforce_size_limit_ok():
    data = b"a" * (MAX_FILE_SIZE - 1)
    file = UploadFile(filename="x.png", file=io.BytesIO(data))

    enforce_size_limit(file)  # should not raise


def test_enforce_size_limit_oversize():
    data = b"a" * (MAX_FILE_SIZE + 1)
    file = UploadFile(filename="x.png", file=io.BytesIO(data))

    with pytest.raises(FileTooLargeError):
        enforce_size_limit(file)

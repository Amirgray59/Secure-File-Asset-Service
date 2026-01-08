
import os
import uuid
from pathlib import Path
from typing import Tuple

from fastapi import UploadFile

from app.assets.security import validate_upload


BASE_DIR = Path("static/img").resolve()
TMP_SUFFIX = ".tmp"



class AssetServiceError(Exception):
    pass


class AssetWriteError(AssetServiceError):
    pass


class AssetNotFoundError(AssetServiceError):
    pass



def _ensure_base_dir() -> None:
    """Ensure base directory exists and is a directory."""
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    if not BASE_DIR.is_dir():
        raise AssetWriteError("Asset base directory is not a directory")



def _generate_filename(ext: str) -> str:
    """Generate collision-free filename."""
    return f"{uuid.uuid4()}.{ext}"


def save_image(file: UploadFile) -> Tuple[str, Path]:
    """
    Validate and persist an uploaded image atomically.

    Returns (asset_id, final_path).
    """
    _ensure_base_dir()

    image_type = validate_upload(file)

    filename = _generate_filename(image_type)
    final_path = (BASE_DIR / filename).resolve()

    if BASE_DIR not in final_path.parents:
        raise AssetWriteError("Resolved path escapes asset directory")

    tmp_path = final_path.with_suffix(final_path.suffix + TMP_SUFFIX)

    try:
        with open(tmp_path, "xb") as tmp:
            while True:
                chunk = file.file.read(1024 * 1024)
                if not chunk:
                    break
                tmp.write(chunk)
            tmp.flush()
            os.fsync(tmp.fileno())

        os.replace(tmp_path, final_path)

    except FileExistsError:
        raise AssetWriteError("Asset collision detected")

    except OSError as exc:
        raise AssetWriteError("Failed to write asset") from exc

    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass

    asset_id = final_path.stem
    return asset_id, final_path



def delete_image(asset_id: str) -> None:
    """
    Delete an existing image asset.
    """
    _ensure_base_dir()

    target = (BASE_DIR / asset_id).resolve()

    if BASE_DIR not in target.parents:
        raise AssetWriteError("Resolved path escapes asset directory")

    if not target.exists():
        raise AssetNotFoundError("Asset not found")

    try:
        target.unlink()
    except OSError as exc:
        raise AssetWriteError("Failed to delete asset") from exc

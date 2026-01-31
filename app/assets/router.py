from __future__ import annotations

from fastapi import APIRouter, File, UploadFile, Response, status
from fastapi.responses import JSONResponse

from app.assets.service import save_image, delete_image, _ensure_base_dir, _get_image_metadata, BASE_DIR
from app.assets.security import validate_image
from app.assets.metadata import add_image_metadata, remove_image_metadata, list_image_ids
from app.assets.service import AssetNotFoundError, AssetWriteError

from pathlib import Path

router = APIRouter()


@router.post(
    "/images",
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"description": "Image uploaded"},
        413: {"description": "Payload too large"},
        415: {"description": "Unsupported media type"},
        500: {"description": "Internal server error"},
    },
)
async def upload_image(file: UploadFile = File(...)):
    validate_image(file)
    saved = save_image(file)

    entry = add_image_metadata(
        asset_id=saved.asset_id,
        relative_path=saved.relative_path,
        mime=saved.mime,
        size=saved.size,
    )

    headers = {"Location": saved.relative_path}
    return JSONResponse(status_code=201, content=entry, headers=headers)

@router.get("/images", status_code=200, responses={
    200: {"description": "List image asset IDs"}
})
async def list_images() : 
    return {"images": list_image_ids()}

@router.delete(
    "/images/{asset_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        204: {"description": "Image deleted"},
        404: {"description": "Not found"},
        500: {"description": "Internal server error"},
    },
)
def delete_image(asset_id: str) -> None:
    _ensure_base_dir()

    image = _get_image_metadata(asset_id)
    relative_path = image["path"] # /static/img/uuid.png

    target = (BASE_DIR / relative_path).resolve()  

    try:
        target.relative_to(BASE_DIR)
    except ValueError:
        raise AssetWriteError("Resolved path escapes asset directory")

    
    if not target.exists():
        raise AssetNotFoundError("Asset file missing")

    try:
        target.unlink()
    except OSError as exc:
        raise AssetWriteError("Failed to delete asset") from exc

    remove_image_metadata(asset_id)

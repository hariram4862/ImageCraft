from io import BytesIO
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.metrics import resize_latency_seconds, resize_requests_total
from app.db import get_session
from app.services.metadata import persist_metadata
from app.services.resize import resize_image
from app.services.storage import upload_to_s3

router = APIRouter()


@router.post("/resize")
async def resize_endpoint(
    image: UploadFile = File(...),
    width: int = Form(...),
    height: int = Form(...),
    session: AsyncSession = Depends(get_session),
):
    if width <= 0 or height <= 0:
        raise HTTPException(status_code=400, detail="Width and height must be positive integers.")

    payload = await image.read()
    if not payload:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    resize_requests_total.inc()
    try:
        with resize_latency_seconds.time():
            resized_bytes, image_format, actual_size = await resize_image(
                payload, (width, height), settings.allowed_formats
            )
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Could not process image: {exc}")

    s3_key = f"{settings.s3_prefix}/resized-{uuid4()}.{image_format.lower()}"
    media_type = f"image/{image_format.lower()}"

    await upload_to_s3(resized_bytes, s3_key, media_type)

    await persist_metadata(
        session=session,
        original_filename=image.filename,
        image_format=image_format,
        requested_size=(width, height),
        actual_size=actual_size,
        s3_key=f"{settings.s3_bucket}/{s3_key}",
    )

    buffer = BytesIO(resized_bytes)
    headers = {
        "x-original-filename": image.filename or "uploaded",
        "x-resized-width": str(actual_size[0]),
        "x-resized-height": str(actual_size[1]),
        "x-storage-key": s3_key,
    }

    return StreamingResponse(buffer, media_type=media_type, headers=headers)

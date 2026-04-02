from sqlalchemy.ext.asyncio import AsyncSession

from app.models.image_metadata import ImageMetadata


async def persist_metadata(
    session: AsyncSession,
    original_filename: str | None,
    image_format: str,
    requested_size: tuple[int, int],
    actual_size: tuple[int, int],
    s3_key: str,
) -> ImageMetadata:
    record = ImageMetadata(
        original_filename=original_filename,
        format=image_format,
        requested_width=requested_size[0],
        requested_height=requested_size[1],
        actual_width=actual_size[0],
        actual_height=actual_size[1],
        s3_key=s3_key,
    )
    session.add(record)
    await session.commit()
    await session.refresh(record)
    return record

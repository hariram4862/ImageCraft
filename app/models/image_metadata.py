import uuid

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class ImageMetadata(Base):
    __tablename__ = "image_metadata"

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    original_filename: Mapped[str | None] = mapped_column(String(255))
    format: Mapped[str] = mapped_column(String(10), nullable=False)
    requested_width: Mapped[int] = mapped_column(Integer, nullable=False)
    requested_height: Mapped[int] = mapped_column(Integer, nullable=False)
    actual_width: Mapped[int] = mapped_column(Integer, nullable=False)
    actual_height: Mapped[int] = mapped_column(Integer, nullable=False)
    s3_key: Mapped[str] = mapped_column(String(512), nullable=False)
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

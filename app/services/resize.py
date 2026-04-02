from io import BytesIO
from typing import Iterable, Tuple

from PIL import Image


async def resize_image(data: bytes, size: Tuple[int, int], allowed_formats: Iterable[str]) -> Tuple[bytes, str, Tuple[int, int]]:
    """Resize the image data while preserving aspect ratio."""

    with Image.open(BytesIO(data)) as original:
        original_format = (original.format or "PNG").upper()
        target_format = original_format if original_format in allowed_formats else "PNG"
        original.thumbnail(size, Image.Resampling.LANCZOS)

        output = BytesIO()
        save_kwargs = {"format": target_format}
        if target_format == "JPEG":
            save_kwargs.update({"quality": 90, "optimize": True})

        original.save(output, **save_kwargs)
        return output.getvalue(), target_format, original.size

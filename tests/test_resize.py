import pytest

from io import BytesIO

from PIL import Image

from app.services.resize import resize_image


def _sample_image_bytes() -> bytes:
    canvas = Image.new("RGB", (128, 128), "navy")
    buffer = BytesIO()
    canvas.save(buffer, format="PNG")
    return buffer.getvalue()


@pytest.mark.asyncio
async def test_resize_maintains_format():
    original = _sample_image_bytes()
    resized, fmt, actual = await resize_image(original, (64, 64), ["PNG", "JPEG"])

    assert resized
    assert fmt in {"PNG", "JPEG"}
    assert len(resized) < len(original)
    assert actual[0] <= 64 and actual[1] <= 64

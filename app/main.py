from fastapi import FastAPI

from app.api.v1.routes import router as image_router
from app.core.config import settings
from app.core.logging_config import configure_logging
from app.core.metrics import metrics_response
from app.db import init_db

logger = configure_logging()

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="ImageCraft Resizer exposes REST endpoints for on-demand GPU-free resizing operations.",
)


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("ImageCraft Resizer starting up")
    await init_db()


app.include_router(image_router, prefix="/api/v1", tags=["resizer"])


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/metrics")
async def metrics() -> object:
    return metrics_response()

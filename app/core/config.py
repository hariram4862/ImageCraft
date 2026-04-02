from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ImageCraft Resizer"
    version: str = "0.1.0"
    allowed_formats: tuple[str, ...] = ("JPEG", "PNG", "BMP", "GIF")
    log_level: str = "info"

    database_url: str = "postgresql+asyncpg://postgres:changeme@localhost/imagecraft"
    s3_bucket: str = "imagecraft-resizer-assets"
    s3_region: str = "us-east-1"
    s3_prefix: str = "resized"
    aws_region: str = "us-east-1"
    ecs_cluster_name: str = "imagecraft-resizer-cluster"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

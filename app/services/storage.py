import logging

import boto3
from botocore.exceptions import ClientError
from fastapi.concurrency import run_in_threadpool

from app.core.config import settings


logger = logging.getLogger(__name__)

_session = boto3.Session(region_name=settings.s3_region)
_s3_client = _session.client("s3")


def _upload_sync(data: bytes, key: str, content_type: str) -> None:
    _s3_client.put_object(
        Bucket=settings.s3_bucket,
        Key=key,
        Body=data,
        ContentType=content_type,
        ACL="private",
    )


async def upload_to_s3(data: bytes, key: str, content_type: str) -> str:
    try:
        await run_in_threadpool(_upload_sync, data, key, content_type)
    except ClientError as exc:
        logger.exception("upload to s3 failed")
        raise
    return f"{settings.s3_bucket}/{key}"

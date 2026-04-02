from prometheus_client import Counter, Histogram, CONTENT_TYPE_LATEST, generate_latest
from fastapi.responses import Response

resize_requests_total = Counter(
    "image_resize_requests_total",
    "Total number of resize requests processed by the API",
)
resize_latency_seconds = Histogram(
    "image_resize_latency_seconds",
    "Distribution of image resize durations in seconds",
)


def metrics_response() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

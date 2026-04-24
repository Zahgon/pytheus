import time
from typing import Any, Dict, Optional

from pytheus.metrics import Histogram


class PytheusMiddlewareASGI:
    def __init__(self, app) -> None:  # type: ignore
        self.app = app

        labels = ["method", "route", "status_code"]

        # 10 bytes -> 100 megabytes
        size_bytes_buckets = (
            10.0,
            100.0,
            1_000.0,
            10_000.0,
            100_000.0,
            1_000_000.0,
            10_000_000.0,
            100_000_000.0,
        )

        self.http_request_duration_seconds = Histogram(
            name="http_request_duration_seconds",
            description="duration of the http request",
            required_labels=labels,
        )
        self.http_request_size_bytes = Histogram(
            name="http_request_size_bytes",
            description="http request size",
            buckets=size_bytes_buckets,
            required_labels=labels,
        )
        self.http_response_size_bytes = Histogram(
            name="http_response_size_bytes",
            description="http response size",
            buckets=size_bytes_buckets,
            required_labels=labels,
        )

    async def __call__(self, scope, receive, send) -> None:  # type: ignore
        if scope["type"] == "http":
            start_request_duration = time.perf_counter()
            status_code: Optional[str]

            async def observed_send(event: Dict[str, Any]):  # type: ignore
                pass

            return await self.app(scope, receive, observed_send)
        else:
            return await self.app(scope, receive, send)

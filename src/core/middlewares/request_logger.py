"""
core/middlewares/request_logger.py

Middleware for structured request/response logging.
Captures method, path, status, headers, latency, and small response bodies.
"""

import time
from typing import Optional

from pydantic import BaseModel, Field
from starlette.datastructures import Headers
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from core.logging import logger


class ResponseInfo(BaseModel):
    headers: Optional[Headers] = Field(default=None, title="Response headers")
    body: str = Field(default="", title="Response body")
    status_code: Optional[int] = Field(default=None, title="Status code")

    class Config:
        arbitrary_types_allowed = True


class RequestLoggerMiddleware:
    """Logs structured request/response data with latency measurement."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        # Only handle HTTP traffic
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        start_time = time.perf_counter()
        response_info = ResponseInfo()

        async def _logging_send(message: Message) -> None:
            if message.get("type") == "http.response.start":
                response_info.headers = Headers(raw=message.get("headers"))
                response_info.status_code = message.get("status")
            elif message.get("type") == "http.response.body":
                if body := message.get("body"):
                    # Decode safely and avoid excessive logging
                    try:
                        decoded = body.decode("utf8")
                        if len(decoded) < 500:  # Truncate very large responses
                            response_info.body += decoded
                        else:
                            response_info.body = "[Truncated large response body]"
                    except Exception:
                        response_info.body = "[Non-text response body]"

            await send(message)

        # Execute request
        await self.app(scope, receive, _logging_send)

        # Logging after response
        elapsed = (time.perf_counter() - start_time) * 1000  # ms
        method = scope.get("method")
        path = scope.get("path")
        status = response_info.status_code or "?"

        logger.bind(middleware="RequestLogger").info(
            f"{method} {path} -> {status} [{elapsed:.2f} ms]"
        )

        # Optional verbose debug log
        if logger.level("DEBUG").no <= 10:
            logger.debug(
                f"Headers: {dict(response_info.headers or {})} | Body: {response_info.body}"
            )

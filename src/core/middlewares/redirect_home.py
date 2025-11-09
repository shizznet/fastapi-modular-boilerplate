"""
core/middlewares/redirect_home.py

Middleware that redirects requests from the root path ("/")
to a default endpoint (e.g., /docs or /health).
"""

from fastapi.responses import RedirectResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from core.logging import logger


class RedirectHomeMiddleware:
    """Redirects '/' to the configured default route."""

    def __init__(self, app: ASGIApp, target_url: str = "/health") -> None:
        self.app = app
        self.target_url = target_url

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        # Only handle HTTP requests
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        path = scope.get("path", "")
        if path == "/":
            logger.debug(f"Redirecting root '/' to {self.target_url}")
            response = RedirectResponse(url=self.target_url)
            await response(scope, receive, send)
        else:
            await self.app(scope, receive, send)

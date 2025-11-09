"""
core/middlewares/error_handler.py

Global middleware for catching and formatting unhandled exceptions.
Integrates with CustomException and logs errors cleanly.
"""

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette import status
from starlette.middleware.base import BaseHTTPMiddleware

from core.exceptions import CustomException, NotFoundException
from core.logging import logger


class ErrorHandlerMiddleware(BaseHTTPMiddleware):
    """Catches unhandled exceptions and formats them into JSON responses."""

    async def dispatch(self, request: Request, call_next):
        try:
            return await call_next(request)

        # -------------------------------
        # Known / Business Exceptions
        # -------------------------------
        except CustomException as exc:
            logger.warning(
                f"[CustomException] {exc.error_code or ''} - {exc.message} "
                f"({request.method} {request.url.path})"
            )
            return JSONResponse(
                status_code=exc.code,
                content={
                    "error_code": exc.error_code,
                    "message": exc.message,
                },
            )

        except NotFoundException as exc:
            logger.info(f"[NotFound] {exc} - {request.method} {request.url.path}")
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content={
                    "error_code": "NOT_FOUND",
                    "message": str(exc),
                },
            )

        # -------------------------------
        # Validation Errors (Request-level)
        # -------------------------------
        except ValueError as exc:
            logger.warning(f"[ValueError] {exc} - {request.method} {request.url.path}")
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={
                    "error_code": "INVALID_REQUEST",
                    "message": str(exc),
                },
            )

        # -------------------------------
        # Unexpected Exceptions
        # -------------------------------
        except Exception as exc:
            logger.exception(
                f"[UnhandledException] {type(exc).__name__}: {exc} "
                f"({request.method} {request.url.path})"
            )
            return JSONResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                content={
                    "error_code": "INTERNAL_SERVER_ERROR",
                    "message": "An unexpected error occurred. Please contact support.",
                },
            )

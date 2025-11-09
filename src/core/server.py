from typing import List

from fastapi import FastAPI, Request
from fastapi.middleware import Middleware
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from api.router import register_routers
from core.config import settings
from core.exceptions import CustomException
from core.logging import get_logger
from core.middlewares.db_session import DBSessionMiddleware
from core.middlewares.error_handler import ErrorHandlerMiddleware
from core.middlewares.redirect_home import RedirectHomeMiddleware
from core.middlewares.request_logger import RequestLoggerMiddleware

logger = get_logger(__name__)


# -------------------------------
# Exception Handling
# -------------------------------
def on_auth_error(request: Request, exc: Exception):
    status_code, error_code, message = 401, None, str(exc)
    if isinstance(exc, CustomException):
        status_code = int(exc.code)
        error_code = exc.error_code
        message = exc.message
    return JSONResponse(
        status_code=status_code,
        content={"error_code": error_code, "message": message},
    )


# -------------------------------
# Middleware Configuration
# -------------------------------
def make_middleware() -> List[Middleware]:
    return [
        Middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        ),
        Middleware(RedirectHomeMiddleware, target_url="/health"),
        Middleware(DBSessionMiddleware),
        Middleware(RequestLoggerMiddleware),
        Middleware(ErrorHandlerMiddleware),
    ]


# -------------------------------
# FastAPI Application Factory
# -------------------------------
def create_app() -> FastAPI:
    app_ = FastAPI(
        title="Club Management API",
        description="Multi-sport club management system backend",
        version="1.0.0",
        docs_url=None if settings.current_env == "production" else "/docs",
        redoc_url=None if settings.current_env == "production" else "/redoc",
        middleware=make_middleware(),
    )

    # Include all versioned routers
    register_routers(app_)

    # Custom exception listener
    @app_.exception_handler(CustomException)
    async def custom_exception_handler(request: Request, exc: CustomException):
        logger.error(f"CustomException: {exc.message}")
        return JSONResponse(
            status_code=exc.code,
            content={"error_code": exc.error_code, "message": exc.message},
        )

    return app_


# -------------------------------
# App instance for Uvicorn
# -------------------------------
app = create_app()

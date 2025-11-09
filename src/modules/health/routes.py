"""
modules.health.routes

Health and readiness endpoints for Club Management API.
Automatically mounted at /v1/health by the central router.
"""

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from core.config import settings
from core.database.session import get_session

router = APIRouter(prefix="", tags=["Health"])


@router.get("/", summary="Application health check")
async def health_check() -> dict:
    """Returns a simple app health status."""
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "environment": settings.current_env,
    }


@router.get("/db", summary="Database connectivity check")
async def db_health_check(db: AsyncSession = Depends(get_session)):
    result = await db.execute(text("SELECT 1"))
    return {"status": "ok" if result.scalar() == 1 else "fail"}

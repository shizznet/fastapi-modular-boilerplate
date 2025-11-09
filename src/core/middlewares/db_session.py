"""
core/middlewares/db_session.py

FastAPI middleware that attaches a scoped async database session
to each request, using ContextVar isolation from core.database.session.
"""

from uuid import uuid4

from fastapi import Request
from sqlalchemy.ext.asyncio import async_scoped_session
from starlette.middleware.base import BaseHTTPMiddleware

from core.database.session import reset_session_context, session, set_session_context
from core.logging import logger


class DBSessionMiddleware(BaseHTTPMiddleware):
    """Middleware that manages per-request DB session lifecycle."""

    async def dispatch(self, request: Request, call_next):
        session_id = str(uuid4())
        context = set_session_context(session_id=session_id)
        logger.bind(middleware="DBSession").debug(
            f"New DB session started: {session_id}"
        )

        try:
            response = await call_next(request)
            # If no exceptions, commit the session implicitly
            await session.commit()
            return response
        except Exception as exc:
            # Rollback the session on any unhandled exception
            logger.exception(
                f"Rolling back DB session {session_id} due to error: {exc}"
            )
            await session.rollback()
            raise
        finally:
            # Always clean up the session and reset the context
            if isinstance(session, async_scoped_session):
                await session.remove()
            else:
                await session.close()
            reset_session_context(context)
            logger.bind(middleware="DBSession").debug(
                f"DB session closed: {session_id}"
            )

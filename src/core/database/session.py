from contextvars import ContextVar, Token

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_scoped_session,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import Session, declarative_base
from sqlalchemy.sql.expression import Delete, Insert, Update

from core.config import settings

session_context: ContextVar[str] = ContextVar("session_context")


def get_session_context() -> str:
    return session_context.get()


def set_session_context(session_id: str) -> Token:
    return session_context.set(session_id)


def reset_session_context(context: Token) -> None:
    session_context.reset(context)


# ----------------------------------------------------------------------
# Engine Setup
# ----------------------------------------------------------------------
engines = {
    "writer": create_async_engine(
        settings.DATABASE_URL, pool_recycle=3600, future=True
    ),
    "reader": create_async_engine(
        settings.DATABASE_URL, pool_recycle=3600, future=True
    ),
}


class RoutingSession(Session):
    """Custom routing session that directs reads/writes to correct engine."""

    def get_bind(self, mapper=None, clause=None, **kwargs):
        if self._flushing or isinstance(clause, (Update, Delete, Insert)):
            return engines["writer"].sync_engine
        return engines["reader"].sync_engine


async_session_factory = async_sessionmaker(
    class_=AsyncSession,
    expire_on_commit=False,
)

session = async_scoped_session(
    session_factory=async_session_factory,
    scopefunc=get_session_context,
)


async def get_session():
    """
    Yields a scoped async database session for FastAPI dependency injection.
    """
    try:
        yield session
    finally:
        await session.remove()


Base = declarative_base()

from uuid import uuid4

from .session import reset_session_context, session, set_session_context


def standalone_session(func):
    """
    Decorator for running isolated DB operations outside of request context.
    Creates its own ContextVar session scope.
    """

    async def _standalone_session(*args, **kwargs):
        session_id = str(uuid4())
        context = set_session_context(session_id=session_id)

        try:
            result = await func(*args, **kwargs)
            await session.commit()
            return result
        except Exception as exc:
            try:
                await session.rollback()
            finally:
                raise exc
        finally:
            await session.remove()
            reset_session_context(context=context)

    return _standalone_session

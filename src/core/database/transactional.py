from enum import Enum
from functools import wraps

from core.database import session


class Propagation(Enum):
    REQUIRED = "required"
    REQUIRED_NEW = "required_new"


class Transactional:
    """Transaction decorator for async functions using SQLAlchemy sessions."""

    def __init__(self, propagation: Propagation = Propagation.REQUIRED):
        self.propagation = propagation

    def __call__(self, function):
        @wraps(function)
        async def decorator(*args, **kwargs):
            try:
                if self.propagation == Propagation.REQUIRED:
                    result = await self._run_required(function, args, kwargs)
                elif self.propagation == Propagation.REQUIRED_NEW:
                    result = await self._run_required_new(function, args, kwargs)
                else:
                    result = await self._run_required(function, args, kwargs)
            except Exception as exc:
                await session.rollback()
                raise exc
            return result

        return decorator

    async def _run_required(self, function, args, kwargs):
        result = await function(*args, **kwargs)
        await session.commit()
        return result

    async def _run_required_new(self, function, args, kwargs):
        await session.begin()
        result = await function(*args, **kwargs)
        await session.commit()
        return result

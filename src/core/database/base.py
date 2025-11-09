from functools import reduce
from typing import Any, Generic, Type, TypeVar

from sqlalchemy import Select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import select

from core.database import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    """Base class for data repositories."""

    def __init__(self, model: Type[ModelType], db_session: AsyncSession):
        self.session: AsyncSession = db_session
        self.model_class: Type[ModelType] = model

    # ----------------------------------------------------------------------
    # CREATE
    # ----------------------------------------------------------------------
    async def create(self, attributes: dict[str, Any] | None = None) -> ModelType:
        """Creates and adds a model instance to the session (not committed)."""
        attributes = attributes or {}
        model = self.model_class(**attributes)
        self.session.add(model)
        return model

    # ----------------------------------------------------------------------
    # READ
    # ----------------------------------------------------------------------
    async def get_all(
        self, skip: int = 0, limit: int = 100, join_: set[str] | None = None
    ) -> list[ModelType]:
        """Returns a list of model instances."""
        query = self._query(join_)
        query = query.offset(skip).limit(limit)

        if join_:
            return await self._all_unique(query)
        return await self._all(query)

    async def get_by(
        self,
        field: str,
        value: Any,
        join_: set[str] | None = None,
        unique: bool = False,
    ) -> ModelType | list[ModelType] | None:
        """Returns one or more model instances matching a field and value."""
        if not hasattr(self.model_class, field):
            raise AttributeError(f"{self.model_class.__name__} has no field '{field}'")

        query = self._query(join_)
        query = self._get_by(query, field, value)

        if join_:
            return await self._all_unique(query)
        if unique:
            return await self._one_or_none(query)
        return await self._all(query)

    # ----------------------------------------------------------------------
    # DELETE
    # ----------------------------------------------------------------------
    async def delete(self, model: ModelType) -> None:
        """Deletes a model instance (not committed)."""
        await self.session.delete(model)

    # ----------------------------------------------------------------------
    # QUERY HELPERS
    # ----------------------------------------------------------------------
    def _query(
        self,
        join_: set[str] | None = None,
        order_: dict | None = None,
    ) -> Select:
        """Builds base SELECT query with optional joins and order."""
        query = select(self.model_class)
        query = self._maybe_join(query, join_)
        query = self._maybe_ordered(query, order_)
        return query

    async def _all(self, query: Select) -> list[ModelType]:
        """Return list of all matching results."""
        result = await self.session.scalars(query)
        return list(result)

    async def _all_unique(self, query: Select) -> list[ModelType]:
        """Return list of unique results."""
        result = await self.session.execute(query)
        return list(result.unique().scalars())

    async def _first(self, query: Select) -> ModelType | None:
        """Return the first record."""
        result = await self.session.scalars(query)
        return result.first()

    async def _one_or_none(self, query: Select) -> ModelType | None:
        """Return exactly one record or None."""
        result = await self.session.scalars(query)
        return result.one_or_none()

    async def _one(self, query: Select) -> ModelType:
        """Return exactly one record (raises if not found)."""
        result = await self.session.scalars(query)
        return result.one()

    async def _count(self, query: Select) -> int:
        """Return count of records for a given query."""
        sub = query.subquery()
        result = await self.session.scalars(select(func.count()).select_from(sub))
        return int(result.one())

    def _sort_by(
        self,
        query: Select,
        sort_by: str,
        order: str | None = "asc",
        model: Type[ModelType] | None = None,
        case_insensitive: bool = False,
    ) -> Select:
        """Return query ordered by the given column."""
        model = model or self.model_class
        if not hasattr(model, sort_by):
            raise AttributeError(f"{model.__name__} has no column '{sort_by}'")

        order_column = (
            func.lower(getattr(model, sort_by))
            if case_insensitive
            else getattr(model, sort_by)
        )
        return query.order_by(
            order_column.desc() if order == "desc" else order_column.asc()
        )

    def _get_by(self, query: Select, field: str, value: Any) -> Select:
        """Filters query by a given field and value."""
        return query.where(getattr(self.model_class, field) == value)

    def _maybe_join(self, query: Select, join_: set[str] | None = None) -> Select:
        """Adds JOINs to query if provided."""
        if not join_:
            return query
        if not isinstance(join_, set):
            raise TypeError("join_ must be a set")
        return reduce(self._add_join_to_query, join_, query)

    def _maybe_ordered(self, query: Select, order_: dict | None = None) -> Select:
        """Adds ORDER BY to query if provided."""
        if not order_:
            return query
        if "asc" in order_ and order_["asc"]:
            for col in order_["asc"]:
                query = query.order_by(getattr(self.model_class, col).asc())
        elif "desc" in order_ and order_["desc"]:
            for col in order_["desc"]:
                query = query.order_by(getattr(self.model_class, col).desc())
        return query

    def _add_join_to_query(self, query: Select, join_: str) -> Select:
        """Dynamically adds JOIN to query using model relationship name."""
        return getattr(self, f"_join_{join_}")(query)

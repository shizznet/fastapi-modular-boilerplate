from typing import Any, Generic, Optional, Type, TypeVar
from uuid import UUID

from pydantic import BaseModel

from core.database import Base, Propagation, Transactional
from core.exceptions import NotFoundException
from core.repository import BaseRepository

ModelType = TypeVar("ModelType", bound=Base)


class BaseController(Generic[ModelType]):
    """Base class for data controllers providing CRUD logic."""

    def __init__(self, model: Type[ModelType], repository: BaseRepository[ModelType]):
        self.model_class = model
        self.repository = repository

    # ----------------------------------------------------------------------
    # READ OPERATIONS
    # ----------------------------------------------------------------------
    async def get_by_id(self, id_: int, join_: Optional[set[str]] = None) -> ModelType:
        """Return a single record by ID or raise NotFound."""
        db_obj = await self.repository.get_by("id", id_, join_=join_, unique=True)
        if not db_obj:
            raise NotFoundException(
                f"{self.model_class.__tablename__.title()} with id {id_} does not exist."
            )
        return db_obj

    async def get_by_uuid(
        self, uuid: UUID, join_: Optional[set[str]] = None
    ) -> ModelType:
        """Return a single record by UUID or raise NotFound."""
        db_obj = await self.repository.get_by("uuid", uuid, join_=join_, unique=True)
        if not db_obj:
            raise NotFoundException(
                f"{self.model_class.__tablename__.title()} with uuid {uuid} does not exist."
            )
        return db_obj

    async def get_all(
        self, skip: int = 0, limit: int = 100, join_: Optional[set[str]] = None
    ) -> list[ModelType]:
        """Return all records with optional pagination."""
        return await self.repository.get_all(skip=skip, limit=limit, join_=join_)

    # ----------------------------------------------------------------------
    # CREATE / DELETE
    # ----------------------------------------------------------------------
    @Transactional(propagation=Propagation.REQUIRED)
    async def create(self, attributes: dict[str, Any]) -> ModelType:
        """Create a new record in the database."""
        return await self.repository.create(attributes)

    @Transactional(propagation=Propagation.REQUIRED)
    async def delete(self, model: ModelType) -> bool:
        """Delete a record from the database."""
        await self.repository.delete(model)
        return True

    # ----------------------------------------------------------------------
    # UTILITIES
    # ----------------------------------------------------------------------
    @staticmethod
    async def extract_attributes_from_schema(
        schema: BaseModel, excludes: Optional[set[str]] = None
    ) -> dict[str, Any]:
        """Extract attributes from Pydantic schema."""
        return schema.model_dump(exclude=excludes, exclude_unset=True)

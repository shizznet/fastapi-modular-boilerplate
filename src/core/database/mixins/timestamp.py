from sqlalchemy import Column, DateTime, func
from sqlalchemy.ext.declarative import declared_attr


class TimestampMixin:
    """Reusable mixin for created_at and updated_at timestamps."""

    @declared_attr
    def created_at(cls):
        return Column(
            DateTime,
            default=func.now(),
            server_default=func.now(),
            nullable=False,
        )

    @declared_attr
    def updated_at(cls):
        return Column(
            DateTime,
            default=func.now(),
            onupdate=func.now(),
            server_default=func.now(),
            nullable=False,
        )

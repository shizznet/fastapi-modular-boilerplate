"""
core/factory.py

Provides a centralized factory for core services and shared singletons.
Acts as the composition root for infrastructure dependencies.
"""

from functools import lru_cache
from typing import Optional

from core.database.session import get_session
from core.logging import logger

# from core.cache import RedisClient  # Example future import


class Factory:
    """
    Factory container for global or shared service instances.
    Keeps creation logic for reusable components in one place.
    """

    # ------------------------------
    # Database session factory
    # ------------------------------
    @staticmethod
    def db():
        """
        Returns a new SQLAlchemy session instance.
        Typically used in dependency injection:
            db = Factory.db()
        """
        return get_session()

    # ------------------------------
    # Logger accessor
    # ------------------------------
    @staticmethod
    @lru_cache
    def get_logger(name: Optional[str] = None):
        """
        Returns a module-specific logger.
        Usage:
            log = Factory.get_logger(__name__)
            log.info("Something happened")
        """
        return logger.bind(module=name or "app")

    # ------------------------------
    # Future service placeholders
    # ------------------------------
    # @staticmethod
    # @lru_cache
    # def cache():
    #     """Returns a Redis client instance."""
    #     return RedisClient()

    # @staticmethod
    # def get_user_controller(db_session=None):
    #     """Example of how a controller could be wired in."""
    #     return UserController(user_repository=UserRepository(db_session))


# Example global instance (optional, for DI containers)
factory = Factory()

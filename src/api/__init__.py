"""
api.v2 package initializer.

Contains all version 2 (v2) API routers.
This version introduces new features and non-breaking improvements.
"""

from fastapi import APIRouter

v2_router = APIRouter(prefix="/v2", tags=["v2"])

# Exporting for potential explicit imports
__all__ = ["v2_router"]

"""
core/security/auth.py

Provides password hashing, verification, and user authentication helpers.
Also exposes a FastAPI dependency to extract the current user from JWT.
"""

from datetime import timedelta

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext

from core.config import settings
from core.exceptions import UnauthorizedException
from core.security.jwt import create_access_token, verify_access_token

# -----------------------------------------------------------
# Password hashing setup
# -----------------------------------------------------------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme for extracting Bearer tokens from headers
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


# -----------------------------------------------------------
# Password utilities
# -----------------------------------------------------------
def hash_password(password: str) -> str:
    """Hashes a plaintext password."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifies a plaintext password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


# -----------------------------------------------------------
# JWT helpers
# -----------------------------------------------------------
def create_user_token(user_id: int, role: str | None = None) -> str:
    """
    Generates a JWT for a given user.
    """
    payload = {"sub": str(user_id), "role": role}
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return create_access_token(payload, expires_delta=access_token_expires)


# -----------------------------------------------------------
# Dependency for FastAPI routes
# -----------------------------------------------------------
def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    """
    FastAPI dependency that verifies JWT and returns payload.
    Raises UnauthorizedException if token is invalid.
    """
    payload = verify_access_token(token)
    if not payload or "sub" not in payload:
        raise UnauthorizedException("Invalid authentication credentials")
    return payload

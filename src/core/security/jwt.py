"""
core/security/jwt.py

Handles JWT creation, verification, and decoding.
Integrates with Dynaconf settings for secret and algorithm configuration.
"""

from datetime import datetime, timedelta
from typing import Any, Optional

from jose import JWTError, jwt

from core.config import settings
from core.exceptions import UnauthorizedException


def create_access_token(
    data: dict[str, Any],
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Create a signed JWT access token.
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta
        if expires_delta
        else timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.HASH_ALGORITHM,
    )
    return encoded_jwt


def verify_access_token(token: str) -> dict[str, Any]:
    """
    Verify and decode a JWT access token.
    Raises UnauthorizedException if invalid or expired.
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.HASH_ALGORITHM],
        )
        return payload
    except JWTError as exc:
        raise UnauthorizedException("Invalid or expired token") from exc


def get_token_expiry(minutes: int | None = None) -> datetime:
    """Utility to calculate expiry timestamp."""
    return datetime.utcnow() + timedelta(
        minutes=minutes or settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

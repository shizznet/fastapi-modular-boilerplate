"""
core/exceptions/base.py

Base application exceptions built on HTTPStatus.
Integrates cleanly with ErrorHandlerMiddleware.
"""

from http import HTTPStatus


class CustomException(Exception):
    """Base custom exception supporting code, error_code, and message."""

    def __init__(
        self,
        message: str | None = None,
        *,
        code: HTTPStatus = HTTPStatus.BAD_REQUEST,
        error_code: str | None = None,
    ):
        self.code = code.value
        self.error_code = error_code or code.name
        self.message = message or code.phrase
        super().__init__(self.message)


# -------------------------------------------------------------------------
# Common HTTP Error Variants
# -------------------------------------------------------------------------
class BadRequestException(CustomException):
    def __init__(self, message: str | None = None):
        super().__init__(message, code=HTTPStatus.BAD_REQUEST)


class UnauthorizedException(CustomException):
    def __init__(self, message: str | None = None):
        super().__init__(message, code=HTTPStatus.UNAUTHORIZED)


class ForbiddenException(CustomException):
    def __init__(self, message: str | None = None):
        super().__init__(message, code=HTTPStatus.FORBIDDEN)


class NotFoundException(CustomException):
    def __init__(self, message: str | None = None):
        super().__init__(message, code=HTTPStatus.NOT_FOUND)


class UnprocessableEntityException(CustomException):
    def __init__(self, message: str | None = None):
        super().__init__(message, code=HTTPStatus.UNPROCESSABLE_ENTITY)


class DuplicateValueException(CustomException):
    def __init__(self, message: str | None = None):
        super().__init__(
            message or "Duplicate value detected", code=HTTPStatus.CONFLICT
        )

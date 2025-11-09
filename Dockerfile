# ===========================================
# Stage 1: Base image with Poetry
# ===========================================
FROM python:3.11-slim AS base

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100 \
    POETRY_VERSION=1.8.3

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev curl && \
    pip install "poetry==$POETRY_VERSION" && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# ===========================================
# Stage 2: Dependency caching layer
# ===========================================
FROM base AS builder

COPY pyproject.toml poetry.lock ./
# Only install dependencies first to leverage Docker caching
RUN poetry config virtualenvs.create false && poetry install --no-root --no-interaction --no-ansi

# Copy project files
COPY . .

# ===========================================
# Stage 3: Runtime image
# ===========================================
FROM python:3.11-slim AS runtime

WORKDIR /app

# Copy installed dependencies and app source from builder
COPY --from=builder /usr/local /usr/local
COPY --from=builder /app /app

# Expose FastAPI port
EXPOSE 8000

# Default environment variables
ENV FASTAPI_ENV=production
ENV PYTHONPATH=/app/src

# Run application
CMD ["poetry", "run", "uvicorn", "src.core.server:app", "--host", "0.0.0.0", "--port", "8000"]

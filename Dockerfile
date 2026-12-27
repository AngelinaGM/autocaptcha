# Python image
FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# uv configuration
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

# Copy project files
COPY . .

# Install dependencies from lock file
RUN uv sync --frozen --no-dev

# Start FastAPI application
CMD ["sh", "-c", "uv run --no-sync uvicorn captcha_service.main:app --host 0.0.0.0 --port ${PORT:-8000} --app-dir src"]
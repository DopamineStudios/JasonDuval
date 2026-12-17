FROM python:3.15-slim

WORKDIR /app

# Install uv for ultra-fast dependency management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy dependency definition files
COPY pyproject.toml uv.lock ./

# Install dependencies without dev group
RUN uv sync --frozen --no-dev --no-install-project

# Copy source code, entrypoint, and config
COPY src/ ./src/
COPY main.py ./

ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/src

CMD ["uv", "run", "python3", "main.py"]

# Use a slim Python image
FROM python:3.12-slim

# Install uv directly from the official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Set the working directory
WORKDIR /app

# Copy dependency files first (for Docker caching)
COPY pyproject.toml uv.lock ./

# Install dependencies using uv (frozen ensures exact versions from the lockfile)
RUN uv sync --frozen --no-dev

# Copy the rest of your application code
COPY . .

# Expose the port Koyeb expects (usually 8000)
EXPOSE 8000

# Run the FastAPI app via uvicorn using the uv environment
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
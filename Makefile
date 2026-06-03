.PHONY: dev prod db-make db-migrate db-rollback sync

# ==============================================================================
# Server Commands
# ==============================================================================

# Run the development server with auto-reloading
dev:
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run the production server (Standard run, no reloading)
prod:
	uv run uvicorn app.main:app --host 0.0.0.0 --port 8000


# ==============================================================================
# Database & Alembic Commands
# ==============================================================================

# Generate a new migration file. 
# Usage: make db-make m="Description of changes"
db-make:
	@if [ -z "$(m)" ]; then \
		echo "Error: Migration message required. Use: make db-make m=\"Your message\""; \
	else \
		uv run alembic revision --autogenerate -m "$(m)"; \
	fi

# Apply all pending migrations to the database
db-migrate:
	uv run alembic upgrade head

# Rollback the most recent migration (safeguard)
db-rollback:
	uv run alembic downgrade -1


# ==============================================================================
# Environment Commands
# ==============================================================================

# Sync Python dependencies using uv
sync:
	uv sync
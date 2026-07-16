.PHONY: env up up-prod down build restart logs ps sh db-sh migrate lint lint-fix test

env:
	@find . -name '.env.example' -not -path '*/node_modules/*' | while read -r example; do \
		target="$${example%.example}"; \
		if [ -f "$$target" ]; then \
			echo "skip: $$target already exists"; \
		else \
			cp "$$example" "$$target"; \
			echo "created: $$target"; \
		fi; \
	done

up: env
	docker compose up --build -d

up-prod: env
	BUILD_TARGET=prod docker compose up --build -d

down:
	docker compose down

down-full:
	docker compose down -v

build:
	docker compose build

restart: down up

migrate:
	docker compose exec backend alembic upgrade head

lint:
	cd backend && uv run ruff check . && uv run ruff format --check .

lint-fix:
	cd backend && uv run ruff check --fix . && uv run ruff format .

test:
	cd backend && uv run pytest -q



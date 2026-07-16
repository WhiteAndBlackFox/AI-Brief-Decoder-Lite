DOCKER := docker
DOCKER_COMPOSE := $(DOCKER) compose
BACKEND_EXEC := $(DOCKER_COMPOSE) exec backend

.PHONY: env up up-prod down down-full build restart migrate mock lint lint-fix test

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
	$(DOCKER_COMPOSE) up --build -d
	$(BACKEND_EXEC) alembic upgrade head
	$(BACKEND_EXEC) python -m app.mock

up-prod: env
	BUILD_TARGET=prod $(DOCKER_COMPOSE) up --build -d
	$(BACKEND_EXEC) alembic upgrade head

down:
	$(DOCKER_COMPOSE) down

down-full:
	$(DOCKER_COMPOSE) down -v

build:
	$(DOCKER_COMPOSE) build

restart: down up

migrate:
	$(BACKEND_EXEC) alembic upgrade head

mock:
	$(BACKEND_EXEC) python -m app.mock

lint:
	cd backend && uv run ruff check . && uv run ruff format --check .

lint-fix:
	cd backend && uv run ruff check --fix . && uv run ruff format .

test:
	cd backend && uv run pytest -q
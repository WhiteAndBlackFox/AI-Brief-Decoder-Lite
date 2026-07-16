DOCKER := docker
DOCKER_COMPOSE := $(DOCKER) compose
BACKEND_EXEC := $(DOCKER_COMPOSE) exec backend

EXTENSION_IMAGE := ai-brief-decoder-extension
EXTENSION_RUN := $(DOCKER) run --rm --user "$$(id -u):$$(id -g)" -e HOME=/tmp \
	-v $(CURDIR)/extension:/app -w /app $(EXTENSION_IMAGE)

.PHONY: env up up-prod down down-full build restart migrate mock lint lint-fix test \
	ext-build-image ext-install ext-dev ext-build ext-compile ext-lint ext-lint-fix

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

ext-build-image:
	$(DOCKER) build -t $(EXTENSION_IMAGE) -f docker/extension/Dockerfile .

ext-install: ext-build-image
	$(EXTENSION_RUN) npm install

ext-dev: ext-install
	$(DOCKER) run --rm --user "$$(id -u):$$(id -g)" -e HOME=/tmp -p 3000:3000 \
		-v $(CURDIR)/extension:/app -w /app $(EXTENSION_IMAGE) npm run dev

ext-build: ext-install
	$(EXTENSION_RUN) npm run build

ext-compile: ext-install
	$(EXTENSION_RUN) npm run compile

ext-lint: ext-install
	$(EXTENSION_RUN) npm run lint
	$(EXTENSION_RUN) npm run format:check

ext-lint-fix: ext-install
	$(EXTENSION_RUN) npm run lint:fix
	$(EXTENSION_RUN) npm run format
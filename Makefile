# ============================================================
# Club Management API - Makefile
# ============================================================

# ------------------------
# Variables
# ------------------------
PROJECT_NAME = club_api
SERVICE_NAME = api
DOCKER_COMPOSE = docker compose
POETRY = poetry

# Default environment files
ENV_FILE = .env
ENV_FILE_PROD = .env.production

# Colors
GREEN  = \033[0;32m
YELLOW = \033[1;33m
CYAN   = \033[0;36m
RESET  = \033[0m

# ------------------------
# Helper Commands
# ------------------------

help:
	@echo ""
	@echo "$(CYAN)Available Commands:$(RESET)"
	@echo "  make build          - Build Docker images"
	@echo "  make up             - Start containers (dev)"
	@echo "  make down           - Stop containers"
	@echo "  make logs           - Tail application logs"
	@echo "  make shell          - Open bash inside API container"
	@echo "  make migrate        - Run Alembic migrations"
	@echo "  make makemigration  - Create new Alembic migration"
	@echo "  make restart        - Restart containers"
	@echo "  make prod-up        - Start production stack"
	@echo "  make prod-down      - Stop production stack"
	@echo "  make clean          - Remove containers, volumes, images"
	@echo ""

# ------------------------
# Local Development
# ------------------------

build:
	@echo "$(YELLOW)Building Docker images...$(RESET)"
	$(DOCKER_COMPOSE) build

up:
	@echo "$(GREEN)Starting local development stack...$(RESET)"
	$(DOCKER_COMPOSE) up

down:
	@echo "$(YELLOW)Stopping containers...$(RESET)"
	$(DOCKER_COMPOSE) down

logs:
	$(DOCKER_COMPOSE) logs -f $(SERVICE_NAME)

shell:
	@echo "$(CYAN)Opening shell inside API container...$(RESET)"
	$(DOCKER_COMPOSE) exec $(SERVICE_NAME) bash

restart:
	@echo "$(YELLOW)Restarting containers...$(RESET)"
	$(DOCKER_COMPOSE) restart

# ------------------------
# Database
# ------------------------

migrate:
	@echo "$(GREEN)Applying Alembic migrations...$(RESET)"
	$(DOCKER_COMPOSE) exec $(SERVICE_NAME) $(POETRY) run alembic upgrade head

makemigration:
	@read -p "Migration name: " name; \
	$(DOCKER_COMPOSE) exec $(SERVICE_NAME) $(POETRY) run alembic revision --autogenerate -m "$$name"

# ------------------------
# Production
# ------------------------

prod-up:
	@echo "$(GREEN)Starting production stack...$(RESET)"
	$(DOCKER_COMPOSE) -f docker-compose.prod.yml --env-file $(ENV_FILE_PROD) up -d

prod-down:
	@echo "$(YELLOW)Stopping production stack...$(RESET)"
	$(DOCKER_COMPOSE) -f docker-compose.prod.yml --env-file $(ENV_FILE_PROD) down

# ------------------------
# Utilities
# ------------------------

clean:
	@echo "$(YELLOW)Cleaning up all containers, images, and volumes...$(RESET)"
	$(DOCKER_COMPOSE) down -v --remove-orphans
	docker system prune -f


# ------------------------
# Code Quality & Linting
# ------------------------

format:
	@echo "$(CYAN)Formatting code with Black and isort...$(RESET)"
	poetry run black src
	poetry run isort src

lint:
	@echo "$(CYAN)Linting code with Ruff...$(RESET)"
	poetry run ruff check src

typecheck:
	@echo "$(CYAN)Running mypy type checks...$(RESET)"
	poetry run mypy src

check:
	@echo "$(CYAN)Running all checks (format + lint + typecheck)...$(RESET)"
	make format
	make lint
	make typecheck

fix:
	@echo "$(CYAN)Auto-fixing formatting and imports...$(RESET)"
	poetry run ruff check src --fix
	poetry run isort src
	poetry run black src
# -------------------------------
# End of Makefile
# -------------------------------

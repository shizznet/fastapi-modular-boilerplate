# ⚡ FastAPI Modular Boilerplate

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Poetry](https://img.shields.io/badge/Poetry-60A5FA?style=for-the-badge&logo=poetry&logoColor=white)
![Mypy](https://img.shields.io/badge/Mypy-checked-blue?style=for-the-badge)
![Ruff](https://img.shields.io/badge/Ruff-lint-green?style=for-the-badge)

A **production-ready FastAPI boilerplate** built for modularity, type safety, and developer speed.  
Perfect for building APIs that are clean, scalable, and consistent across teams.

---

## 📖 Table of Contents

1. [Overview](#-overview)
2. [Features](#-features)
3. [Architecture](#-architecture)
4. [Getting Started](#️-getting-started)
5. [Configuration](#️-configuration)
6. [Developer Workflow](#-developer-workflow)
7. [Quality & Typing](#-quality--typing)
8. [Makefile & Dev Commands](#-makefile--dev-commands)
9. [Tech Stack](#-tech-stack)
10. [Extending the Boilerplate](#-extending-the-boilerplate)
11. [Best Practices](#-best-practices)
12. [License](#-license)

---

## 🚀 Overview

This boilerplate gives you a **complete FastAPI + PostgreSQL foundation** for any new project.  
It comes with:

- Clean **module-based architecture**
- Asynchronous **SQLAlchemy 2.0 ORM**
- **Mypy-typed** data layer and controllers
- **Ruff**, **Black**, and **isort** integration for linting & formatting
- **Dynaconf** for environment-based configuration
- **Docker Compose** for dev/prod orchestration
- **Makefile** automation for everything from build to test

---

## 🌟 Features

| Category | Description |
|-----------|-------------|
| 🧱 **Modular Architecture** | Each feature lives inside its own `src/modules/<feature>` folder |
| ⚙️ **Async ORM** | SQLAlchemy 2.0 async with type-safe BaseRepository |
| 🧩 **Typed Controllers** | Fully Mypy-compatible controllers with strong typing |
| 🐳 **Docker + Compose** | One-command spin-up for local & production |
| 🧰 **Makefile Automation** | Developer shortcuts for build, lint, migrate, deploy |
| 🧹 **Code Quality Suite** | Ruff, Black, isort, and Mypy pre-commit hooks |
| 🔑 **JWT Auth Ready** | Foundation for OAuth2 & token-based auth |
| 🪶 **Alembic Migrations** | Async database migrations |
| ⚙️ **Dynaconf Config** | Multi-environment config via `.env`, `.secrets.toml`, `settings.toml` |
| ☁️ **CI/CD Ready** | GitHub Actions template and Docker build-ready |

---

## 🧭 Architecture

```text
.
├── alembic/                     # Database migrations
├── config/
│   ├── settings.toml            # Base + environment config
│   └── .secrets.toml            # Secrets (gitignored)
├── src/
│   ├── core/                    # Shared logic (DB, middlewares, security, typing)
│   ├── modules/                 # Feature-based modules
│   │   └── health/              # Example health module
│   ├── api/                     # Dynamic router loader
│   ├── utils/                   # Helper utilities (datetime, etc.)
│   └── main.py                  # Entrypoint
├── docker-compose.yml           # Local dev stack
├── Dockerfile                   # Multi-stage build
├── Makefile                     # Command automation
├── pyproject.toml               # Poetry dependencies + lint config
├── poetry.lock
└── README.md
```

---

## ⚙️ Getting Started

### 1️⃣ Clone the Boilerplate

```bash
git clone https://github.com/<your-org>/<your-project>.git
cd <your-project>
```

### 2️⃣ Setup Environment

```bash
cp .env.example .env
```

Edit `.env` for your local setup:

```bash
FASTAPI_ENV=development
DBSERVER=localhost
DBPORT=5432
DBUSER=postgres
DBPASSWORD=postgres
DBNAME=club_db
```

### 3️⃣ Run Locally (Docker)

```bash
make build
make up
```

Visit:
👉 <http://localhost:8000/health>

Stop:

```bash
make down
```

---

## ⚙️ Configuration

| File | Description |
|------|-------------|
| `.env` | Local environment overrides |
| `.env.example` | Developer reference |
| `.env.production.example` | Template for production |
| `config/settings.toml` | Default and environment-level config |
| `config/.secrets.toml` | Sensitive data (gitignored) |

---

## 🧑‍💻 Developer Workflow

All developer tools are managed through **Poetry** and **pre-commit hooks**.

```bash
# Install all dependencies (main + dev)
poetry install

# Initialize pre-commit
poetry run pre-commit install

# Run all checks
make check
```

### 💡 Format + Lint + Typecheck

```bash
make format
make lint
make typecheck
```

Auto-fix everything:

```bash
make fix
```

---

## 🧰 Quality & Typing

| Tool | Purpose | Command |
|------|----------|----------|
| **Black** | Auto-format code | `make format` |
| **isort** | Sort imports | `make format` |
| **Ruff** | Lint for unused imports, style, etc. | `make lint` |
| **Mypy** | Type-check async code | `make typecheck` |
| **Pre-commit** | Run checks before commit | `poetry run pre-commit run --all-files` |

### 🧩 Example: Mypy Clean

``` text
Success: no issues found in 48 source files
```

---

## 🧱 Makefile & Dev Commands

| Command | Description |
|----------|-------------|
| `make build` | Build Docker images |
| `make up` | Start dev stack |
| `make down` | Stop containers |
| `make logs` | Tail app logs |
| `make shell` | Enter API container |
| `make migrate` | Apply Alembic migrations |
| `make makemigration` | Generate new migration |
| `make format` | Run Black + isort |
| `make lint` | Run Ruff |
| `make typecheck` | Run Mypy |
| `make fix` | Auto-fix imports & style |
| `make prod-up` | Start production stack |
| `make prod-down` | Stop production stack |

---

## 🧱 Tech Stack

| Layer | Technology |
|--------|-------------|
| **Framework** | FastAPI |
| **Database** | PostgreSQL (asyncpg) |
| **ORM** | SQLAlchemy 2.0 Async |
| **Migrations** | Alembic |
| **Config** | Dynaconf |
| **Logging** | Loguru |
| **Security** | JWT (python-jose, passlib) |
| **Dev Tools** | Poetry, Makefile, Ruff, Black, Mypy |
| **Containerization** | Docker + Compose |
| **Automation** | Pre-commit |
| **Testing** | Pytest-ready |

---

## 🧩 Extending the Boilerplate

To add a new module:

``` text
src/modules/players/
├── __init__.py
├── routes.py
├── repository.py
├── services.py
├── models.py
└── schemas.py
```

```python
# routes.py
from fastapi import APIRouter

router = APIRouter(prefix="/players", tags=["Players"])

@router.get("/")
async def list_players():
    return {"players": []}
```

✅ Automatically discovered by the router loader at startup.

---

## 🧠 Best Practices

- Keep **shared code** inside `core/`
- Keep **modules self-contained**
- Add all new models to **Alembic revisions**
- Use **Typed Dicts or Pydantic** for data contracts
- Run `make check` before committing
- Avoid hardcoding — prefer `settings.<VAR>` from Dynaconf
- Always write **async DB calls** with `await`

---

## 🪶 License

<!-- Update this section to reflect your project's actual license. -->
Released under the **MIT License** — free for personal and commercial use.

<!-- If your project uses a different license, specify it here and include a LICENSE file in your repository. -->
## 🏁 Python FastAPI Backend Summary

> **Note:** This project is a Python FastAPI backend boilerplate, not a C++ project.

This boilerplate is now:

- 🧩 Modular and scalable  
- 🧱 Type-safe (Mypy checked)  
- 🧰 Tooling integrated (Ruff + Black + isort + pre-commit)  
- 🐳 Dockerized for production  
- ⚙️ CI/CD ready  

> “Build once, reuse everywhere.” 🚀

- ⚙️ CI/CD ready  

> “Build once, reuse everywhere.” 🚀

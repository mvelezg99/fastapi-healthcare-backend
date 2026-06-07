# FastAPI Healthcare Backend (BlueSky ABA)

A clinical backend API designed for ABA (Applied Behavior Analysis) Therapy Clinics. Built to handle patient records, therapy sessions, and integrations with external healthcare systems like openFDA.

## Tech Stack

* **Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Async, strongly typed)
* **Environment & Dependencies:** [Poetry](https://python-poetry.org/)
* **Task Runner:** [Taskipy](https://github.com/taskipy/taskipy) (Similar to `npm run`)
* **Linter & Formatter:** [Ruff](https://docs.astral.sh/ruff/)
* **Pre-commit Hooks:** [pre-commit](https://pre-commit.com/)

---

## Quick Start

### 1. Prerequisites

* Python `>= 3.12`
* Poetry installed globally (`pip install poetry`)

### 2. Installation

Clone the repository and install the exact dependencies from the `poetry.lock` file:

```bash
# Setup the virtual environment and install dependencies
poetry install

# Install pre-commit hooks to protect your commits
poetry run pre-commit install
```

### 3. Run the Development Server

Spin up the local API:

```bash
poetry run task start
```

## Available Scripts

We use `taskipy` to manage daily development commands. Run them using `poetry run task <command>`:

* `start` — Starts the Uvicorn server with hot-reload.
* `lint` — Runs Ruff to find code issues and bugs.
* `format` — Runs Ruff to auto-format the codebase.
* `test` — Runs Pytest with coverage (coming soon).

## API Documentation

FastAPI auto-generates the OpenAPI specification. Once the server is running, visit:

* Swagger UI (Interactive): <http://127.0.0.1:8000/docs>
* ReDoc: <http://127.0.0.1:8000/redoc>

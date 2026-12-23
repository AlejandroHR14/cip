# CIP — Development Environment

## Supported environment

Primary local platform: Windows 10/11 with PowerShell.

Validated toolchain on 2026-12-22:

- Git with access to `https://github.com/AlejandroHR14/cip.git`.
- Python 3.12.10, selected by `.python-version`.
- uv 0.14.0.
- Node.js 22.22.0, recorded in `.node-version`.
- npm 10.9.4.
- Docker Engine 29.10.2.
- Docker Compose plugin 5.8.1 through the `docker compose` command.

Python is constrained to `>=3.12,<3.13`; Node is constrained to major 22 and npm to major 10. Patch upgrades must update locks and rerun all checks.

## Dependency policy

### Backend

- `backend/pyproject.toml` is the source of direct runtime and development dependencies.
- `backend/uv.lock` records the exact cross-platform resolution and hashes.
- Runtime and development dependencies are separated through the `dev` dependency group.
- `backend/requirements.txt` is a deprecated marker and must not receive dependencies.
- Docker uses `uv sync --frozen --no-dev`, so an outdated lock fails the build instead of resolving silently.

Commands:

```powershell
cd backend
uv sync --frozen
uv run python --version
uv run pytest
```

To intentionally change a dependency:

```powershell
cd backend
uv add <package>
# or: uv add --dev <package>
uv lock --check
uv run pytest
```

Review `pyproject.toml` and `uv.lock` together.

The root `.env` is consumed by Docker Compose. Pydantic resolves an application `.env` from the process working directory, so do not assume `uv run` from `backend/` reads the root file. Unit tests need no database. Run the integrated application through Compose; if a future native backend process needs environment values, pass/export them explicitly and document that workflow.

### Frontend

- `frontend/package.json` records direct dependencies and required Node/npm majors.
- `frontend/package-lock.json` lockfile v3 is versioned.
- Local and container installs use `npm ci`; `npm install` is reserved for intentional dependency changes.

Commands:

```powershell
cd frontend
npm ci
npm run build
npm audit
npm test
```

`npm test` currently reports “No test files found” and exits with code 1. This is a known quality gap, not a passing suite.

## Local stack without native databases

PostgreSQL and Redis run only in Docker. Ollama remains disabled unless the `ai` profile is explicitly selected.

```powershell
Copy-Item .env.example .env
```

Replace `POSTGRES_PASSWORD` with a long URL-safe random value, then:

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps

curl.exe --fail http://127.0.0.1:8000/api/v1/health
curl.exe --fail http://127.0.0.1:8080/api/v1/health
docker compose exec postgres pg_isready -U cip -d cip
docker compose exec redis redis-cli ping
```

Expected services: `postgres`, `redis`, `backend` and `frontend`, all healthy. `docker compose ps ollama` must be empty unless AI work was explicitly approved.

Stop containers while preserving data volumes:

```powershell
docker compose down
```

Delete volumes only when data loss is intentional:

```powershell
docker compose down --volumes
```

## Published ports

- Frontend: `127.0.0.1:8080`.
- Backend: `127.0.0.1:8000`.
- Vite development server: `127.0.0.1:5173`.
- PostgreSQL: internal Docker network only.
- Redis: internal Docker network only.
- Ollama: `127.0.0.1:11434` only when profile `ai` is explicitly started.

Set `FRONTEND_BIND_IP` or `BACKEND_BIND_IP` to a non-loopback address only for a reviewed LAN/deployment scenario.

## Secrets

- `.env`, `.env.*`, `secrets/` and common private-key extensions are ignored.
- `.env.example` is intentionally versioned and must contain placeholders only.
- A production secret accidentally committed must be revoked and rotated; a later deletion is insufficient.
- Compose currently interpolates `POSTGRES_PASSWORD` into `DATABASE_URL`, so use a URL-safe value. A production secret-file integration remains future hardening.

## Quality tooling evaluation

No lint/format dependency was added in this preparation task. Recommended CIP-009 stack:

- **Python lint and format: Ruff.** One fast tool replaces multiple overlapping linters/import sorters and provides deterministic formatting.
- **Python typing: mypy.** Mature support for CI and typed FastAPI/Pydantic/SQLAlchemy code. Adopt strictness incrementally per module.
- **TypeScript typing: `tsc`.** Already authoritative through `tsc -b`; no second type checker is needed.
- **TypeScript/React lint: ESLint with typescript-eslint and react-hooks.** Catches semantic and hooks issues that TypeScript does not.
- **Frontend formatting: Prettier.** Useful for TSX/CSS/JSON after formatting policy is approved; it should not duplicate ESLint rules.

Before adding these dependencies, define exact scripts, baseline rules and CI gates in a dedicated CIP-009 change. Avoid Git hooks until checks are stable in CI.

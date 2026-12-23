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
uv lock --check
uv run python --version
uv run ruff check .
uv run ruff format --check .
uv run mypy app tests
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
npm run lint
npm run format
npm run typecheck
npm test
npm run build
npm audit --audit-level=high
```

Vitest valida los estados checking, online y offline de `App.tsx`.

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
curl.exe --fail http://127.0.0.1:8000/api/v1/ready
curl.exe --fail http://127.0.0.1:8080/api/v1/health
curl.exe --fail http://127.0.0.1:8080/api/v1/ready
docker compose exec postgres pg_isready -U cip -d cip
docker compose exec redis redis-cli ping
docker compose logs backend --tail 50
```

Expected services: `postgres`, `redis`, `backend` and `frontend`, all healthy. `/health` is liveness and stays `200` if the process is up. `/ready` checks PostgreSQL (`SELECT 1`) and Redis (`PING`) with timeouts and returns `503` if either dependency is unavailable. `docker compose ps ollama` must be empty unless AI work was explicitly approved.

If readiness fails:

1. `docker compose ps` to see which service is unhealthy.
2. `docker compose logs postgres redis backend`.
3. Confirm `POSTGRES_PASSWORD` is URL-safe and present in `.env`.
4. Restore a paused dependency with `docker compose unpause <service>` or `docker compose start <service>`.
5. Recheck `/api/v1/ready`. Do not run `docker compose down --volumes` unless data loss is intentional.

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

## Quality tooling

Installed CIP-009 stack:

- **Python lint and format: Ruff.**
- **Python typing: mypy in strict mode.**
- **TypeScript typing: `tsc`.**
- **TypeScript/React lint: ESLint with typescript-eslint and react-hooks.**
- **Frontend formatting: Prettier.**
- **Frontend tests: Vitest + Testing Library.**

GitHub Actions runs these gates on pull requests and pushes to `main`. The green run for this closure is https://github.com/AlejandroHR14/cip/actions/runs/51238104713. Avoid Git hooks until CI remains stable.

## Integration tests

Unit tests do not need Docker. Real PostgreSQL/Redis checks use the Compose overlay:

```powershell
$env:POSTGRES_PASSWORD = "replace_with_a_url_safe_password"
docker compose -f docker-compose.yml -f compose.test.yml up -d --wait postgres redis
$env:CIP_RUN_INTEGRATION_TESTS = "1"
$env:DATABASE_URL = "postgresql+asyncpg://cip:$($env:POSTGRES_PASSWORD)@127.0.0.1:55432/cip"
$env:REDIS_URL = "redis://127.0.0.1:56379/0"
cd backend
uv run pytest -q -m integration
cd ..
docker compose -f docker-compose.yml -f compose.test.yml down --volumes
```

The overlay publishes PostgreSQL and Redis only on loopback for the duration of the test.

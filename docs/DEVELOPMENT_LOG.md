# CIP — Development Log

## 2026-12-22 — Iteración 1: cierre de logging, errores, infraestructura, calidad y readiness

### Objetivo

Completar CIP-004, CIP-007, CIP-008, CIP-009 y CIP-010 sin iniciar Market Data ni Ollama.

### Funcionalidades desarrolladas

- Logging JSON con `LOG_LEVEL`, request ID y redacción de secretos.
- Envelope de error uniforme documentado en ADR-009.
- SQLAlchemy 2 async y Redis asyncio administrados por lifespan.
- `/api/v1/health` como liveness y `/api/v1/ready` como readiness.
- Ruff, mypy strict, ESLint, Prettier y Vitest.
- Workflow de GitHub Actions y overlay Compose de integración.
- Nginx reenvía `X-Request-ID`.

No se implementó CIP-011 a CIP-016 ni se inició Ollama.

### Archivos relevantes

- `backend/app/core/logging.py`, `context.py`, `middleware/request_context.py`
- `backend/app/core/exceptions.py`, `database.py`, `redis.py`, `resources.py`, `lifespan.py`
- `backend/app/api/exception_handlers.py`, `routes/health.py`
- `backend/tests/`, `compose.test.yml`, `.github/workflows/ci.yml`
- `frontend/src/App.test.tsx`, `eslint.config.js`
- `docs/DECISIONS/ADR-009-API-ERROR-ENVELOPE.md`

### Pruebas y validaciones ejecutadas

- `uv lock --check`, `ruff check`, `ruff format --check`, `mypy app tests`: exitosos.
- `uv run pytest -q`: `18 passed, 1 skipped`.
- `uv run pytest -q -m integration`: `1 passed`.
- Frontend: lint, format, typecheck, `3` tests Vitest, build y `npm audit --audit-level=high` exitosos.
- Stack Docker: cuatro servicios healthy; health/ready directos y vía Nginx `200`.
- Redis pausado: health `200`, ready `503`; restaurado: ready `200`.
- PostgreSQL pausado: health `200`, ready `503`; restaurado: ready `200`.
- Shutdown backend: log `infrastructure.closed`.
- Volumen PostgreSQL: probe sobrevivió a `docker compose down`.
- GitHub Actions run `51237458993`: falló porque `setup-python` no encontró 3.12.10 en Ubuntu 26.04.
- CI se corrigió para instalar Python con `uv python install` en Ubuntu 24.04.
- GitHub Actions run `51238104713`: backend, frontend, integración y Compose verdes.

### Resultado

CIP-004, CIP-007, CIP-008, CIP-009 y CIP-010 quedan completadas. CIP-005 permanece diferida. Avance global: 9/63 (14.29%). No se inició Iteración 2A.

### Problemas conocidos

- Logs de Uvicorn incluyen `color_message` ANSI.
- Secretos Compose siguen visibles por inspección privilegiada del contenedor.
- CIP-005 permanece diferida.

### Próximos pasos

Revisar el handoff. No iniciar Iteración 2A sin aprobación explícita.

## 2026-12-22 — Iteración 1: entorno reproducible y validación Docker

### Objetivo

Preparar Windows para desarrollo con Python 3.12, uv, Node.js 22, npm y Docker; validar Git/GitHub y el stack local; proponer despliegue Ubuntu 24.04 sin iniciar Market Data ni Ollama.

### Funcionalidades desarrolladas

- GitHub remoto y sincronización de `main` verificados.
- Política de ramas, commits, secretos y validaciones en `CONTRIBUTING.md`.
- `.gitignore` ampliado y `.gitattributes` añadido.
- Backend migrado a `pyproject.toml` + `uv.lock`; runtime y desarrollo separados.
- Frontend fijado a Node 22/npm 10 con `package-lock.json`; Docker usa `npm ci`.
- Tooling Vite/Vitest actualizado para eliminar vulnerabilidades conocidas del lock inicial.
- Dockerfiles con instalaciones frozen y `.dockerignore`.
- Healthchecks de backend/frontend; puertos web en loopback; PostgreSQL/Redis internos.
- Default inseguro de `DATABASE_URL` eliminado.
- Runbooks de desarrollo Windows y propuesta de despliegue Ubuntu/Contabo.
- Evaluación de Ruff, mypy, ESLint y Prettier documentada sin añadirlos.

No se implementó CIP-011 a CIP-016 ni se inició Ollama.

### Archivos relevantes

- `.python-version`, `.node-version`, `.gitattributes`, `.gitignore`, `.env.example`
- `CONTRIBUTING.md`
- `backend/pyproject.toml`, `backend/uv.lock`, `backend/Dockerfile`, `backend/.dockerignore`
- `frontend/package.json`, `frontend/package-lock.json`, `frontend/Dockerfile`, `frontend/.dockerignore`
- `docker-compose.yml`
- `docs/DEVELOPMENT_ENVIRONMENT.md`, `docs/DEPLOYMENT_UBUNTU.md`
- `docs/DECISIONS/ADR-008-REPRODUCIBLE-DEPENDENCIES.md`

### Pruebas y validaciones ejecutadas

- Git: remoto `https://github.com/AlejandroHR14/cip.git` accesible; `HEAD` remoto coincidió con local antes de estos cambios; divergencia `0/0`.
- `git check-ignore`: `.env*`, venvs, `node_modules`, `dist`, logs, temporales, `secrets/` y claves privadas ignorados; `.env.example` intencionalmente versionado.
- Toolchain: Python 3.12.10, uv 0.14.0, Node 22.22.0, npm 10.9.4, Docker 29.10.2 y Compose plugin 5.8.1.
- `uv lock` y `uv sync --frozen`: exitosos, 35 paquetes resueltos.
- Primer `uv run pytest -q`: falló en colección porque `app` no estaba en `pythonpath`; se configuró pytest.
- Segundo `uv run pytest -q`: `1 passed`, con una advertencia Starlette/httpx.
- Lock npm inicial: 6 vulnerabilidades de desarrollo (3 moderadas, 3 críticas), runtime 0.
- Vite/Vitest/plugin React actualizados; `npm ci`, `npm run build` y `npm audit`: exitosos, 0 vulnerabilidades.
- `npm test`: falló porque no existen archivos de test.
- `docker compose config --quiet`: exitoso.
- `docker compose up --build -d`: imágenes backend/frontend construidas; cuatro servicios iniciados.
- PostgreSQL, Redis, backend y frontend: `healthy`.
- Liveness directo y a través de Nginx: `{"status":"ok"}`.
- `pg_isready`: accepting connections; `redis-cli ping`: `PONG`.
- `docker compose ps ollama`: vacío; Ollama no se inició.
- `docker compose down`: exitoso; volúmenes conservados.

### Resultado

CIP-001, CIP-002 y CIP-003 satisfacen sus criterios y se marcan completadas. CIP-004, CIP-005, CIP-009 y CIP-010 permanecen en progreso por integración/readiness, evaluación Ollama, tooling/CI y hardening pendientes. Avance global: 4/63 (6.35%).

### Problemas conocidos

- No hay tests frontend.
- TestClient emite una advertencia de deprecación Starlette/httpx.
- La aplicación no conecta todavía PostgreSQL/Redis.
- No hay lint, typecheck backend ni CI.
- Production Compose, reverse proxy, secret files, backups y observabilidad aún son propuestas.

### Próximos pasos

Cerrar CIP-007 a CIP-010 y completar la integración requerida por CIP-004 antes de solicitar aprobación de Iteración 2A. No iniciar Market Data automáticamente.

## 2026-12-22 — Iteración 1: auditoría e inicialización formal

> Registro histórico del estado inicial. Sus bloqueantes de Git/toolchain/Docker fueron superados por la entrada de entorno reproducible del mismo día; se conserva para trazabilidad.

### Objetivo

Determinar el estado real del repositorio, establecer la fuente de verdad documental y preparar Iteración 2 sin implementar Market Data.

### Funcionalidades desarrolladas

- Documentación persistente de visión, arquitectura, roadmap, checklist y estado.
- Identificadores permanentes CIP-001 a CIP-063 para V1 y V2.
- ADR individuales para las decisiones fundacionales.
- Descomposición de Market Data en Iteraciones 2A, 2B y 2C.
- Registro explícito de implementación real, scaffolding, riesgos y bloqueantes.

No se agregó ni modificó funcionalidad de Market Data.

### Archivos relevantes

- `docs/PROJECT_OVERVIEW.md`
- `docs/ROADMAP.md`
- `docs/IMPLEMENTATION_CHECKLIST.md`
- `docs/ARCHITECTURE.md`
- `docs/PROJECT_STATUS.md`
- `docs/DECISIONS/`
- `docs/architecture-decisions.md`

### Pruebas y validaciones ejecutadas

- `git status --short --branch`: falló; el directorio no es un repositorio Git.
- `python --version`: Python 3.11.4; no coincide con objetivo 3.12.
- `python -m pytest -q`: no ejecutado; `pytest` no está instalado.
- `python -m compileall -q app tests`: exitoso con Python 3.11.4; valida sintaxis, no comportamiento.
- `node --version`: Node.js 18.17.0; no coincide con objetivo 22.
- `npm install --no-package-lock`: exitoso; no se creó lockfile.
- `npm run build`: exitoso con TypeScript y Vite.
- `npm test`: falló porque no existen archivos de test.
- `npm audit --omit=dev`: no pudo ejecutarse porque no existe lockfile.
- `docker --version` / `docker compose config -q`: no ejecutables; Docker no está instalado o no está en PATH.

Durante `npm install`, npm informó 6 vulnerabilidades en el árbol resuelto (3 moderadas y 3 críticas). Sin lockfile no existe una resolución versionada y reproducible; se debe generar el lockfile con Node 22 y evaluar el reporte antes de clasificar impacto de runtime.

### Resultado

La auditoría y documentación formal quedaron implementadas. La Iteración 1 sigue en progreso: 1 de 63 tareas globales está verificablemente completada. El frontend compila, pero su conectividad y la base completa no están validadas en integración.

### Problemas conocidos

- Git no inicializado.
- Python 3.12, dependencias backend y Docker no disponibles.
- PostgreSQL, Redis y Ollama son infraestructura no integrada.
- Contraseña de desarrollo por defecto en `config.py`.
- Sin lockfile, tests frontend, lint, tipado backend o CI.
- Liveness no comprueba readiness.
- Exposición del frontend no restringida a loopback por defecto.

### Próximos pasos

Cerrar CIP-001, CIP-002, CIP-004 y CIP-009/CIP-010 antes de iniciar Iteración 2A. Después, revisar y aprobar solo el alcance CIP-011 a CIP-016.

# Crypto Intelligence Platform (CIP)

Plataforma incremental de inteligencia de mercado. La primera versión es exclusivamente de análisis: **no contiene ejecución de órdenes ni necesita credenciales de Binance**.

## Arquitectura inicial

- `frontend/`: React + TypeScript + Vite.
- `backend/`: FastAPI, configuración Pydantic y endpoint de salud.
- PostgreSQL: persistencia futura de mercado, noticias y diario.
- Redis: cache y mensajería futura.
- Ollama: servicio opcional, aislado bajo el profile `ai`.

Se comienza con un monolito modular. No se introducen microservicios ni entrenamiento de modelos hasta que exista una necesidad validada.

## Documentación del proyecto

La fuente de verdad persistente se mantiene en:

- [Visión y alcance](docs/PROJECT_OVERVIEW.md)
- [Roadmap e iteraciones](docs/ROADMAP.md)
- [Checklist verificable](docs/IMPLEMENTATION_CHECKLIST.md)
- [Arquitectura](docs/ARCHITECTURE.md)
- [Decisiones arquitectónicas](docs/architecture-decisions.md)
- [Entorno de desarrollo](docs/DEVELOPMENT_ENVIRONMENT.md)
- [Despliegue Ubuntu propuesto](docs/DEPLOYMENT_UBUNTU.md)
- [Registro de desarrollo](docs/DEVELOPMENT_LOG.md)
- [Estado ejecutivo](docs/PROJECT_STATUS.md)

No se debe inferir el avance únicamente por la presencia de archivos o contenedores. El checklist solo marca como completadas las tareas con evidencia.

## Requisitos

- Git.
- Python 3.12 y [uv](https://docs.astral.sh/uv/) para desarrollo backend.
- Node.js 22 LTS y npm 10 para desarrollo frontend.
- Docker Engine + Docker Compose plugin para el stack completo.

## Primer arranque

```powershell
Copy-Item .env.example .env
```

Edita `.env` y establece `POSTGRES_PASSWORD` con una contraseña larga, aleatoria y URL-safe. Después:

```powershell
docker compose config
docker compose up --build -d
docker compose ps
```

URLs locales:

- Dashboard: http://localhost:8080
- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Health: http://localhost:8000/api/v1/health
- Ready: http://localhost:8000/api/v1/ready

Comprobación:

```powershell
curl.exe --fail http://127.0.0.1:8000/api/v1/health
curl.exe --fail http://127.0.0.1:8000/api/v1/ready
curl.exe --fail http://127.0.0.1:8080/api/v1/health
curl.exe --fail http://127.0.0.1:8080/api/v1/ready
```

Respuesta esperada de liveness:

```json
{"status":"ok"}
```

## Ollama (opcional)

No iniciar en el primer arranque. Cuando el servidor tenga recursos suficientes:

```powershell
docker compose --profile ai up -d ollama
docker compose exec ollama ollama list
```

La API de Ollama queda publicada únicamente en loopback del host. No expongas el puerto 11434 a Internet.

## Pruebas backend

```powershell
cd backend
uv sync --frozen
uv lock --check
uv run ruff check .
uv run ruff format --check .
uv run mypy app tests
uv run pytest
```

`backend/pyproject.toml` y `backend/uv.lock` son la fuente reproducible. `requirements.txt` ya no contiene dependencias.

## Build y pruebas frontend

```powershell
cd frontend
npm ci
npm run lint
npm run format
npm run typecheck
npm test
npm run build
npm audit
```

Vitest cubre los estados checking/online/offline de la consulta de liveness.

## Iteración 1 — alcance

Iteración 1 comprende CIP-001 a CIP-010: gobierno Git, backend, frontend, PostgreSQL/Redis, Ollama opcional, documentación, logging, excepciones, toolchain/CI y seguridad/readiness. La lista autoritativa, sus criterios y su estado están en el [roadmap](docs/ROADMAP.md) y el [checklist](docs/IMPLEMENTATION_CHECKLIST.md).

La presencia actual de contenedores o código base no implica que la iteración esté completada; consulta [el estado ejecutivo](docs/PROJECT_STATUS.md) para conocer las validaciones pendientes del entorno.

## Siguiente iteración

Después de cerrar Iteración 1, Market Data se entregará en incrementos revisables:

1. **Iteración 2A:** contrato de proveedor, Binance REST público, OHLCV, validación, PostgreSQL/Alembic e idempotencia.
2. **Iteración 2B:** WebSocket, reconexión, resincronización, ingesta y API.
3. **Iteración 2C:** primer consumo de datos reales en el dashboard.

No se implementará todo en un único cambio. El acceso a red quedará detrás de contratos para que dominio y casos de uso no dependan del exchange.

## Seguridad y despliegue

- No subir `.env` al repositorio.
- No configurar API keys de trading en esta etapa.
- No exponer PostgreSQL, Redis ni Ollama públicamente.
- En servidor, publicar el frontend detrás de HTTPS y un reverse proxy/firewall. El backend queda enlazado a loopback por defecto; no publiques PostgreSQL, Redis ni Ollama.
- El usuario de PostgreSQL de producción debe tener contraseña robusta y acceso de red restringido.

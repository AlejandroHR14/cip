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
- [Registro de desarrollo](docs/DEVELOPMENT_LOG.md)
- [Estado ejecutivo](docs/PROJECT_STATUS.md)

No se debe inferir el avance únicamente por la presencia de archivos o contenedores. El checklist solo marca como completadas las tareas con evidencia.

## Requisitos

- Docker Engine + Docker Compose v2.
- Git.
- Para desarrollo local opcional: Python 3.12 y Node.js 22.

## Primer arranque

```bash
cp .env.example .env
```

Edita `.env` y establece `POSTGRES_PASSWORD` con una contraseña larga y aleatoria. Después:

```bash
docker compose config
docker compose up --build -d
docker compose ps
```

URLs locales:

- Dashboard: http://localhost:8080
- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Health: http://localhost:8000/api/v1/health

Comprobación:

```bash
curl http://localhost:8000/api/v1/health
```

Respuesta esperada:

```json
{"status":"ok"}
```

## Ollama (opcional)

No iniciar en el primer arranque. Cuando el servidor tenga recursos suficientes:

```bash
docker compose --profile ai up -d ollama
docker compose exec ollama ollama list
```

La API de Ollama queda publicada únicamente en loopback del host. No expongas el puerto 11434 a Internet.

## Pruebas backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pytest
```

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

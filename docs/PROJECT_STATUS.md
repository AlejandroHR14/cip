# CIP — Project Status

**Actualizado:** 2026-12-22  
**Fase actual:** V1 — Crypto Intelligence Platform  
**Iteración actual:** Iteración 1 — Fundación formal y operativa  
**Avance verificable:** 4/63 tareas = **6.35%**

## Resumen ejecutivo

La base de desarrollo es reproducible y está validada en Windows: GitHub está conectado, Python 3.12/uv y Node.js 22/npm tienen locks versionables, y Docker Compose construyó y ejecutó PostgreSQL, Redis, backend y frontend con healthchecks. La API respondió directa y a través de Nginx. Ollama permaneció deshabilitado.

La fundación no debe declararse terminada. La aplicación aún no abre conexiones PostgreSQL/Redis, no existe readiness real, faltan tests frontend, logging, errores centralizados, lint/tipado y CI.

## Últimas funcionalidades completadas

- **CIP-001:** Repositorio Git, remoto GitHub, política y exclusiones validados.
- **CIP-002:** Backend FastAPI validado con Python 3.12.10 y pytest.
- **CIP-003:** Frontend validado con Node.js 22, build y conectividad end-to-end.
- **CIP-006:** Fuente de verdad documental y ADR.

## Trabajo en progreso

- **CIP-004:** contenedores y healthchecks validados; falta conectividad desde código de aplicación.
- **CIP-005:** profile Ollama definido y exclusión del arranque base comprobada; falta evaluación de hardware/arranque cuando se apruebe.
- **CIP-009:** versiones y locks implementados; faltan lint, tipado y CI.
- **CIP-010:** binds, secretos y healthchecks mejorados; falta readiness real y hardening de producción.

## Trabajo pendiente inmediato

- CIP-007: logging estructurado.
- CIP-008: manejo centralizado de excepciones.
- CIP-009: adoptar herramientas de calidad y CI.
- CIP-010: readiness, secret files/manager y operación segura de producción.

## Bloqueantes de validación

1. `npm test` falla porque no existen tests frontend.
2. No hay CI que repita las validaciones.
3. La aplicación no comprueba PostgreSQL/Redis; solo Compose valida sus contenedores.
4. No existe configuración de producción aprobada para Ubuntu/Contabo.

## Riesgos principales

- El endpoint de salud es liveness y no valida PostgreSQL/Redis.
- No hay CI, lint ni typecheck backend.
- TestClient emite una advertencia de deprecación de Starlette/httpx.
- Los secretos de Compose siguen visibles para usuarios privilegiados mediante inspección del contenedor.
- PostgreSQL, Redis y Ollama pueden confundirse con integración funcional aunque siguen siendo scaffolding de aplicación.

## Próxima iteración recomendada

Antes de Market Data, completar el cierre operativo de Iteración 1:

1. Crear la primera prueba frontend y hacer que `npm test` sea una validación real.
2. Implementar logging estructurado y manejo centralizado de errores.
3. Aprobar e incorporar Ruff, mypy, ESLint y Prettier con reglas mínimas.
4. Establecer CI para locks, pytest, frontend build/tests, audit y Compose config.
5. Implementar conexiones/readiness antes de considerar CIP-004/CIP-010 completadas.

Una vez aprobado ese cierre, comenzar **Iteración 2A (CIP-011 a CIP-016)**: contrato de proveedor, Binance REST público, OHLCV, validación, Alembic/PostgreSQL e idempotencia. WebSocket y dashboard quedan fuera de ese primer incremento.

## Decisiones pendientes de aprobación

- Reglas concretas de Ruff/mypy/ESLint/Prettier y severidad inicial de CI.
- Resolución de la deprecación TestClient/httpx sin introducir un cambio inmaduro.
- Formato de secretos y production Compose para Ubuntu/Contabo.
- Proveedor inicial de noticias, sujeto a due diligence.
- Modelo Ollama, sujeto a inventario de hardware y licencia.

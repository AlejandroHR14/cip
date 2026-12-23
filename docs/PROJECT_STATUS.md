# CIP — Project Status

**Actualizado:** 2026-12-22  
**Fase actual:** V1 — Crypto Intelligence Platform  
**Iteración actual:** Iteración 1 — Fundación formal y operativa  
**Avance verificable:** 1/63 tareas = **1.59%**

## Resumen ejecutivo

La aplicación tiene un foundation slice: FastAPI implementa liveness, React implementa la consulta de estado y Docker Compose describe PostgreSQL, Redis, backend, frontend y Ollama opcional. La documentación formal está verificada y el frontend compila, pero su conectividad no fue validada end-to-end.

La fundación no debe declararse terminada. No hay repositorio Git, el backend no pudo probarse en el entorno objetivo, Docker no está disponible y los servicios de datos no están integrados con la aplicación.

## Últimas funcionalidades completadas

- **CIP-006:** Fuente de verdad documental y ADR.

## Trabajo en progreso

- **CIP-001:** estructura presente; falta inicializar y gobernar Git.
- **CIP-002:** backend implementado mínimamente; falta validar con Python 3.12 y pytest y eliminar default inseguro.
- **CIP-003:** UI y consulta de liveness implementadas; build exitoso, pero falta validación end-to-end con backend y Node 22.
- **CIP-004:** Compose define PostgreSQL/Redis; falta validar y conectar.
- **CIP-005:** profile Ollama definido; falta validación de runtime/hardware.

## Trabajo pendiente inmediato

- CIP-007: logging estructurado.
- CIP-008: manejo centralizado de excepciones.
- CIP-009: lockfiles, versiones objetivo, pruebas, lint, tipado y CI.
- CIP-010: readiness, healthchecks, secretos y operación local segura.

## Bloqueantes de validación

1. Docker no está instalado o no está disponible en PATH.
2. Solo está disponible Python 3.11.4; el proyecto requiere Python 3.12.
3. Las dependencias backend, incluido pytest, no están instaladas.
4. Solo está disponible Node.js 18.17.0; el objetivo acordado es Node.js 22.
5. No existe lockfile frontend.

## Riesgos principales

- `backend/app/core/config.py` contiene una contraseña de desarrollo por defecto.
- El endpoint de salud es liveness y no valida PostgreSQL/Redis.
- El frontend se publica en todas las interfaces por defecto.
- No hay CI ni verificaciones automáticas.
- PostgreSQL, Redis y Ollama pueden confundirse con integración funcional aunque son scaffolding.
- `npm install` informó vulnerabilidades, pero sin lockfile no hay resolución estable que auditar.

## Próxima iteración recomendada

Antes de Market Data, completar el cierre operativo de Iteración 1:

1. Inicializar Git y comprobar exclusión de `.env`, caches, `node_modules` y `dist`.
2. Instalar/seleccionar Python 3.12, Node.js 22 y Docker Compose v2.
3. Crear entornos reproducibles y lockfiles; ejecutar pytest, frontend tests/build y Compose.
4. Corregir configuración insegura, readiness y healthchecks.
5. Establecer CI mínimo.

Una vez aprobado ese cierre, comenzar **Iteración 2A (CIP-011 a CIP-016)**: contrato de proveedor, Binance REST público, OHLCV, validación, Alembic/PostgreSQL e idempotencia. WebSocket y dashboard quedan fuera de ese primer incremento.

## Decisiones pendientes de aprobación

- Política exacta de bind del frontend en desarrollo: loopback por defecto o acceso LAN explícito.
- Estrategia de dependencias Python: `pyproject.toml` con lock o requirements separados y hashes.
- Herramientas de calidad: Ruff y mypy/pyright para backend; ESLint para frontend.
- Proveedor inicial de noticias, sujeto a due diligence.
- Modelo Ollama, sujeto a inventario de hardware y licencia.

# CIP — Project Status

**Actualizado:** 2026-12-22  
**Fase actual:** V1 — Crypto Intelligence Platform  
**Iteración actual:** Iteración 1 — Fundación formal y operativa  
**Avance verificable:** 9/63 tareas = **14.29%**

## Resumen ejecutivo

CIP-004, CIP-007, CIP-008, CIP-009 y CIP-010 quedaron cerradas con evidencia local y CI verde. FastAPI conecta PostgreSQL y Redis, distingue liveness de readiness, registra JSON con request ID y responde errores con un contrato uniforme. CIP-005 permanece diferida: Ollama es opcional y no se inició. Iteración 2A no se ha empezado.

## Últimas funcionalidades completadas

- **CIP-004:** integración real de PostgreSQL y Redis desde el backend.
- **CIP-007:** logging JSON, request ID y redacción de secretos.
- **CIP-008:** excepciones centralizadas y envelope de error.
- **CIP-009:** Ruff, mypy, ESLint, Prettier, Vitest y GitHub Actions verdes.
- **CIP-010:** readiness real, degradación controlada y runbook local.

## Trabajo en progreso

- **CIP-005:** Ollama permanece opcional y fuera del arranque base; falta evaluación de hardware cuando se apruebe.

## Trabajo pendiente inmediato

- Revisar el handoff y, solo con aprobación explícita, comenzar CIP-011.
- No fusionar a `main` sin revisión del PR draft.

## Bloqueantes de validación

1. CIP-005 sigue diferida por decisión de no iniciar Ollama.
2. No existe configuración de producción aprobada para Ubuntu/Contabo.

## Riesgos principales

- Los secretos de Compose siguen visibles para usuarios privilegiados mediante inspección del contenedor.
- Los logs de Uvicorn todavía incluyen `color_message` con códigos ANSI dentro del JSON.
- Ollama sigue siendo scaffolding opcional, no una integración de aplicación.

## Próxima iteración recomendada

Revisar este cierre y, únicamente con aprobación explícita, comenzar **Iteración 2A (CIP-011 a CIP-016)**: contrato de proveedor, Binance REST público, OHLCV, validación, Alembic/PostgreSQL e idempotencia.

## Decisiones pendientes de aprobación

- Merge de `feat/iteration-1-foundation-completion` a `main`.
- Formato de secretos y production Compose para Ubuntu/Contabo.
- Proveedor inicial de noticias, sujeto a due diligence.
- Modelo Ollama, sujeto a inventario de hardware y licencia.

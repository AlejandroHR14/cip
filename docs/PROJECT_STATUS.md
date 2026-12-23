# CIP — Project Status

**Actualizado:** 2026-12-22  
**Fase actual:** V1 — Crypto Intelligence Platform  
**Iteración actual:** Iteración 1 — Fundación formal y operativa  
**Avance verificable:** 8/63 tareas = **12.70%**

## Resumen ejecutivo

La fundación operativa ya conecta FastAPI con PostgreSQL y Redis, expone liveness y readiness, registra logs JSON con request ID y responde errores con un contrato uniforme. Las herramientas de calidad locales pasan. La Iteración 1 permanece abierta porque CIP-009 exige CI verde en GitHub y el primer run falló al instalar Python 3.12.10 en Ubuntu 26.04.

No se inició Market Data ni Ollama.

## Últimas funcionalidades completadas

- **CIP-004:** integración real de PostgreSQL y Redis desde el backend.
- **CIP-007:** logging JSON, request ID y redacción de secretos.
- **CIP-008:** excepciones centralizadas y envelope de error.
- **CIP-010:** readiness real, degradación controlada y runbook local.

## Trabajo en progreso

- **CIP-005:** Ollama permanece opcional y no se inició; falta evaluación de hardware cuando se apruebe.
- **CIP-009:** Ruff, mypy, ESLint, Prettier, Vitest y el workflow existen; falta un run de GitHub Actions en verde.

## Trabajo pendiente inmediato

- Corregir CI para instalar Python 3.12 de forma reproducible y obtener checks verdes.
- No comenzar CIP-011 hasta revisión del handoff y aprobación explícita.

## Bloqueantes de validación

1. GitHub Actions falló en `setup-python` porque Ubuntu 26.04 no ofrece CPython 3.12.10.
2. CIP-005 sigue diferida por decisión de no iniciar Ollama.
3. No existe configuración de producción aprobada para Ubuntu/Contabo; eso pertenece a una etapa posterior.

## Riesgos principales

- Los secretos de Compose siguen visibles para usuarios privilegiados mediante inspección del contenedor.
- Los logs de Uvicorn todavía incluyen `color_message` con códigos ANSI dentro del JSON.
- CIP-009 no puede declararse cerrado mientras CI no esté verde.
- PostgreSQL/Redis ya están integrados; Ollama sigue siendo scaffolding opcional.

## Próxima iteración recomendada

Cerrar CIP-009 con CI verde. Después, revisar este handoff y solo entonces aprobar **Iteración 2A (CIP-011 a CIP-016)**.

## Decisiones pendientes de aprobación

- Merge de `feat/iteration-1-foundation-completion` a `main`.
- Formato de secretos y production Compose para Ubuntu/Contabo.
- Proveedor inicial de noticias, sujeto a due diligence.
- Modelo Ollama, sujeto a inventario de hardware y licencia.

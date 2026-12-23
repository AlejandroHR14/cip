# ADR-006 — API versionada y acceso same-origin

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

React consume FastAPI en desarrollo y despliegue. Los contratos crecerán y podrán cambiar.

## Problema

URLs directas y CORS amplio aumentan configuración y superficie. Contratos sin versión dificultan evolucionar clientes.

## Alternativas consideradas

- Frontend llamando directamente al puerto backend con CORS.
- API sin prefijo de versión.
- Proxy same-origin y endpoints bajo `/api/v1`.

## Decisión

El frontend usa rutas relativas. Vite o Nginx proxifican `/api`; la API pública se versiona bajo `/api/v1`. CORS se limita a orígenes explícitos para escenarios que realmente lo requieran.

## Consecuencias

- Despliegue browser más simple y menor dependencia de CORS.
- Nginx/Vite forman parte del camino de integración.
- Cambios incompatibles requieren nueva versión o migración explícita.
- Se deben añadir pruebas de contrato y, cuando aporte valor, generación de tipos desde OpenAPI.

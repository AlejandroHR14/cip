# ADR-008 — Dependencias reproducibles con uv y npm

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

CIP se desarrolla en Windows y se construye en contenedores Linux. Los manifests con rangos sin lock producían resoluciones distintas y mezclaban dependencias Python de runtime y pruebas.

## Problema

Instalaciones no deterministas dificultan reproducir errores, auditar vulnerabilidades y garantizar que desarrollo, CI y Docker usan el mismo árbol.

## Alternativas consideradas

- Continuar con `requirements.txt` y `npm install` sin locks.
- Generar requirements fijados mediante pip-tools.
- Usar Poetry para Python y npm lock para frontend.
- Usar uv project mode con `uv.lock` y npm con `package-lock.json`.

## Decisión

El backend usa `pyproject.toml` como manifest, `uv.lock` como resolución versionada y `uv sync --frozen`. El frontend usa npm, versiona `package-lock.json` y se instala con `npm ci`.

Python se restringe a 3.12 y Node.js a la línea 22 LTS. Los Dockerfiles consumen los locks y fallan si están desactualizados.

## Consecuencias

- Desarrollo y contenedores comparten resoluciones exactas.
- Los cambios de dependencias deben modificar manifest y lock en el mismo cambio.
- uv se convierte en herramienta requerida para desarrollo backend.
- `requirements.txt` deja de ser fuente de verdad.
- Los locks deben revisarse y auditarse periódicamente, no actualizarse a ciegas.

# ADR-005 — Ollama como runtime local opcional

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

CIP quiere resumir noticias y explicar contexto con modelos locales, pero el hardware disponible todavía no se ha evaluado.

## Problema

Hacer obligatorio un LLM puede impedir el arranque, consumir recursos excesivos o forzar un modelo inadecuado.

## Alternativas consideradas

- API de IA externa obligatoria.
- Ollama y un modelo grande instalados automáticamente.
- Contrato de proveedor con Ollama opcional y degradación funcional.

## Decisión

Ollama será un adapter opcional bajo un profile de Docker Compose. No se descargan modelos hasta evaluar RAM, VRAM, latencia y licencia. La plataforma analítica base funciona sin LLM.

## Consecuencias

- Menor exposición de datos a terceros y mayor control local.
- Capacidad y calidad dependen del hardware/modelo.
- La aplicación debe manejar indisponibilidad y timeouts.
- Cambiar runtime o modelo no modifica el dominio.

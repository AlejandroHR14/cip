# ADR-001 — Monolito modular

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

CIP abarca datos, análisis, noticias, IA, señales, backtesting y simulación. El dominio y la carga operativa aún evolucionan.

## Problema

Se necesitan límites mantenibles sin asumir prematuramente costos de despliegue distribuido, consistencia de red y observabilidad de microservicios.

## Alternativas consideradas

- Monolito sin límites internos.
- Monolito modular.
- Microservicios por capacidad desde el inicio.

## Decisión

Construir un monolito modular FastAPI. Los módulos separan dominio, aplicación, infraestructura y presentación solo cuando esas capas tienen responsabilidad real.

## Consecuencias

- Despliegue, pruebas e integración iniciales más simples.
- Transacciones y refactors entre límites inmaduros son menos costosos.
- Se requiere disciplina para impedir dependencias cruzadas.
- Un módulo solo se extraerá si métricas de escala, aislamiento o ownership lo justifican.

# ADR-007 — Integridad temporal y prevención de sesgos

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

Indicadores, señales y backtests pueden parecer correctos aunque utilicen datos que no estaban disponibles en el momento simulado.

## Problema

Look-ahead bias, uso de velas abiertas y mezclas de datasets invalidan resultados y pueden producir confianza falsa.

## Alternativas consideradas

- Confiar en revisión manual.
- Corregir sesgos después de construir estrategias.
- Diseñar contratos, reloj y pruebas temporales desde Market Data.

## Decisión

Las decisiones históricas solo observan datos disponibles hasta su timestamp. Las velas cerradas son el registro histórico autoritativo. Backtesting separa development, validation y out-of-sample, y cada indicador incluye pruebas de prefijos temporales.

## Consecuencias

- La ingestión debe distinguir actualizaciones de cierres.
- Algoritmos deben documentar warm-up y timestamps efectivos.
- Las pruebas requieren fixtures temporales y escenarios anti-look-ahead.
- Resultados pueden ser más conservadores, pero son técnicamente defendibles.

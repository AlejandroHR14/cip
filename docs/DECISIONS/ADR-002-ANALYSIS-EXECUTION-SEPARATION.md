# ADR-002 — Separación de análisis y ejecución

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

CIP utiliza reglas, estadísticas e IA para explicar mercado y proponer escenarios. Una salida analítica puede ser incierta o incorrecta.

## Problema

Permitir que IA o estrategias ejecuten directamente crea riesgo financiero, elude controles deterministas y dificulta auditoría.

## Alternativas consideradas

- IA con acceso directo al exchange.
- Estrategia conectada directamente a ejecución.
- Flujo con validación y Risk Manager independiente.

## Decisión

V1 no incluye trading real. En V2 el único flujo permitido será:

`AI / Strategy Proposal -> Signal Validation -> Risk Manager -> Execution Engine`

El Risk Manager será determinista, fail-closed e independiente. El Execution Engine no aceptará instrucciones directas de IA.

## Consecuencias

- Se reduce el riesgo de acciones no autorizadas.
- Las propuestas, decisiones y rechazos son auditables.
- V2 requiere contratos y estados explícitos adicionales.
- Paper trading y aprobación humana son condiciones previas a live.

# ADR-003 — Datos públicos y abstracción de proveedor

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

La primera fuente de mercado será Binance para BTC/USDT y ETH/USDT. En el futuro pueden existir otros exchanges o proveedores.

## Problema

Acoplar casos de uso y dominio a payloads o clientes Binance dificultaría pruebas, sustitución y soporte multi-provider.

## Alternativas consideradas

- Usar el cliente Binance directamente en endpoints.
- Crear modelos de dominio con campos propios de Binance.
- Definir puertos internos e implementar adapters externos.

## Decisión

El módulo Market Data define contratos y tipos internos. Binance REST y WebSocket serán adapters de infraestructura que usan solo endpoints públicos durante V1. No se crean ni requieren API keys.

## Consecuencias

- Dominio y pruebas no dependen de red ni de un exchange concreto.
- Los adapters deben traducir símbolos, intervalos, errores y límites.
- La abstracción se mantiene mínima y se amplía con casos reales, no hipotéticos.
- El soporte de un segundo proveedor requerirá una implementación, no cambios al núcleo.

# Crypto Intelligence Platform (CIP) — Project Overview

## Visión

CIP será una plataforma de inteligencia de mercado de criptomonedas orientada a explicar condiciones, oportunidades y riesgos mediante datos cuantitativos, noticias, sentimiento e inteligencia artificial local. No es un bot que delega decisiones financieras a un modelo.

La plataforma se construye como un monolito modular y evoluciona mediante entregas pequeñas, verificables y potencialmente desplegables.

## Objetivos

- Obtener y conservar datos de mercado actuales e históricos.
- Analizar precio, volumen, volatilidad, tendencia e indicadores sin utilizar información futura.
- Relacionar noticias y sentimiento con activos y condiciones de mercado.
- Generar explicaciones y escenarios trazables, sin inventar datos.
- Producir señales basadas en reglas y métricas explícitas.
- Evaluar estrategias mediante backtesting y paper trading antes de considerar ejecución real.
- Mantener seguridad, observabilidad, pruebas y documentación como partes del producto.

## Principios de funcionamiento

1. Los datos y cálculos deterministas son la fuente de verdad; la IA interpreta contexto.
2. Ningún modelo de IA puede ejecutar órdenes, acceder a secretos ni omitir controles de riesgo.
3. Las integraciones externas se conectan mediante contratos definidos por la aplicación o el dominio.
4. El dominio no depende de FastAPI, SQLAlchemy, Binance, Ollama ni componentes React.
5. Las señales no son garantías de rentabilidad y su confianza no se presenta como probabilidad sin calibración.
6. El trading real permanece deshabilitado durante V1 y no se habilita por defecto en V2.
7. Una funcionalidad solo se considera completada cuando cumple criterios de aceptación y existe evidencia verificable.

## Alcance V1 — Plataforma analítica

V1 comprende:

- Fundación operativa: backend, frontend, PostgreSQL, Redis, Docker Compose, configuración, calidad y documentación.
- Market Data Engine con datos públicos, inicialmente Binance, BTC/USDT y ETH/USDT.
- Dashboard de mercado con TradingView Lightweight Charts.
- Análisis técnico, noticias, sentimiento e inteligencia artificial local opcional.
- Señales explicables basadas en reglas.
- Backtesting con control de sesgos.
- Paper trading sin dinero real.
- Observabilidad, backups, seguridad y documentación de despliegue.

V1 excluye expresamente API keys de trading, órdenes reales, retiros, apalancamiento y ejecución automatizada.

## Alcance V2 — Automated Trading Platform

V2 solo puede iniciarse después de validar V1. Comprende:

- Integración autenticada de exchange con mínimo privilegio y sin permisos de retiro.
- Gestión segura de secretos.
- Risk Manager independiente y determinista.
- Motor de órdenes y posiciones.
- Límites de capital, pérdidas, drawdown y posiciones.
- Kill switch, circuit breakers, auditoría y aprobación explícita para pasar de paper a live.

Flujo obligatorio:

`AI / Strategy Proposal -> Signal Validation -> Risk Manager -> Execution Engine`

La IA nunca se comunica directamente con el Execution Engine.

## Restricciones

- Python objetivo: 3.12. Frontend objetivo: Node.js 22.
- Monolito modular; no introducir microservicios sin evidencia operativa que los justifique.
- No entrenar un LLM desde cero ni descargar modelos grandes automáticamente.
- Ollama es opcional y debe evaluarse contra el hardware disponible.
- No usar datos simulados como si fueran datos reales.
- No guardar secretos en Git ni exponer PostgreSQL, Redis u Ollama públicamente.
- No introducir predicciones antes de definir calidad, procedencia y separación temporal de datos.

## Estado general verificado al 2026-12-22

La fundación existe, pero no está cerrada:

- Implementado: aplicación FastAPI mínima, endpoint liveness, interfaz React inicial, proxy Nginx/Vite, definiciones Compose para PostgreSQL y Redis, y perfil opcional de Ollama.
- Compilado: frontend de producción con Node.js 18.17.0; el proyecto declara Node.js 22 como objetivo.
- Validado estáticamente: sintaxis del backend con Python 3.11.4.
- No validado en ejecución: backend y pruebas pytest, porque Python 3.12 y las dependencias no están disponibles en el entorno.
- No validado: Docker Compose y servicios, porque Docker no está instalado.
- Preparado, no implementado: integración de PostgreSQL, Redis, Ollama y Binance en el código de aplicación.
- Ausente: repositorio Git, lockfile frontend, migraciones Alembic, logging estructurado, manejo centralizado de excepciones, tests frontend y CI.

El avance ejecutivo y los bloqueantes se mantienen en [PROJECT_STATUS.md](PROJECT_STATUS.md). Los identificadores inmutables y el orden de entrega se mantienen en [ROADMAP.md](ROADMAP.md).

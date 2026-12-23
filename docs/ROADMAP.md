# CIP — Roadmap

## Convenciones

- Los identificadores `CIP-NNN` son permanentes y no se reutilizan.
- El orden indica dependencias recomendadas, no autorización automática para implementar.
- Cada iteración requiere aprobación de alcance antes de comenzar.
- Los estados y la evidencia se mantienen en [IMPLEMENTATION_CHECKLIST.md](IMPLEMENTATION_CHECKLIST.md).

## Fase V1 — Crypto Intelligence Platform

### Iteración 1 — Fundación formal y operativa

**Objetivo:** establecer una base reproducible, segura, comprobable y documentada.

**Tareas:** CIP-001 a CIP-010.

- CIP-001: Inicialización y gobierno del repositorio Git.
- CIP-002: Backend FastAPI base y contrato de liveness.
- CIP-003: Frontend React/Vite base y estado de conectividad.
- CIP-004: PostgreSQL y Redis en Docker Compose.
- CIP-005: Ollama opcional mediante profile.
- CIP-006: Fuente de verdad documental y ADR.
- CIP-007: Logging estructurado y correlation/request ID.
- CIP-008: Manejo centralizado de excepciones y errores API.
- CIP-009: Toolchain reproducible, lint, tipado, tests y CI.
- CIP-010: Baseline de seguridad, health/readiness y operación local.

**Dependencias:** ninguna.

**Criterios de aceptación:** Git inicializado; backend y frontend reproducibles con versiones objetivo; Compose validado; liveness y readiness diferenciados; pruebas y checks mínimos automatizados; documentación sincronizada; ningún secreto versionado.

**Pruebas necesarias:** pytest, build y tests frontend, lint/tipado, `docker compose config`, health/readiness e integración del stack.

**Resultado esperado:** base lista para agregar el primer módulo de dominio sin ocultar deuda de infraestructura.

### Iteración 2 — Market Data Engine

Iteración 2 es un objetivo de producto dividido en incrementos pequeños. No se debe implementar todo en un único cambio.

#### Iteración 2A — REST histórico y persistencia

**Objetivo:** obtener y persistir velas cerradas desde una integración pública y reemplazable.

**Tareas:** CIP-011 a CIP-016.

- CIP-011: Contrato independiente de proveedor de mercado.
- CIP-012: Binance REST Adapter público para precios.
- CIP-013: Histórico OHLCV para BTC/USDT y ETH/USDT en 1m, 5m, 15m, 1h, 4h y 1d.
- CIP-014: Modelo y validación de velas y temporalidades.
- CIP-015: SQLAlchemy 2, Alembic y persistencia PostgreSQL de velas.
- CIP-016: Escritura idempotente y prevención de duplicados.

**Dependencias:** CIP-001, CIP-002, CIP-004, CIP-006, CIP-008 a CIP-010.

**Criterios de aceptación:** dominio sin dependencia de Binance/FastAPI/SQLAlchemy; solo endpoints públicos; paginación, límites y timeouts controlados; velas cerradas válidas; restricciones únicas en base de datos; migraciones reproducibles.

**Pruebas necesarias:** unidades de mapeo y validación, respuestas HTTP simuladas, integración PostgreSQL, idempotencia y casos de proveedor inválido/interrumpido.

**Resultado esperado:** historial real consultable y persistido sin duplicados.

#### Iteración 2B — Streaming y resiliencia

**Objetivo:** mantener datos recientes mediante WebSocket sin sacrificar consistencia.

**Tareas:** CIP-017 a CIP-021.

- CIP-017: Binance WebSocket Adapter público.
- CIP-018: Reconexión con backoff, resuscripción y resincronización.
- CIP-019: Caso de uso de ingestión y ciclo de vida del worker.
- CIP-020: API v1 de consulta de precios y velas.
- CIP-021: Pruebas de integración y resiliencia de Market Data.

**Dependencias:** Iteración 2A.

**Criterios de aceptación:** solo se persisten velas cerradas; la reconexión no duplica datos; REST rellena huecos; el fallo del stream es observable y no corrompe historial; API versionada con validación y paginación.

**Pruebas necesarias:** unidades WebSocket, secuencias simuladas de desconexión, integración DB, contrato API y prueba controlada con datos públicos reales.

**Resultado esperado:** flujo continuo y recuperable de datos.

#### Iteración 2C — Primer consumo real en dashboard

**Objetivo:** mostrar datos reales del Market Data Engine sin lógica de negocio en React.

**Tareas:** CIP-022 a CIP-024.

- CIP-022: Resumen de mercado y watchlist BTC/USDT–ETH/USDT.
- CIP-023: Gráfico OHLCV con TradingView Lightweight Charts.
- CIP-024: Selector de temporalidad, volumen y estado de conexión.

**Dependencias:** CIP-020 y CIP-021.

**Criterios de aceptación:** no hay datos mock presentados como reales; estados loading/empty/error/reconnecting; timestamps y zonas horarias explícitos; cambio de temporalidad consistente.

**Pruebas necesarias:** componentes, cliente API, estados de error y validación end-to-end.

**Resultado esperado:** primer vertical slice de datos públicos reales.

### Iteración 3 — Technical Analysis Engine

**Objetivo:** calcular indicadores deterministas sin look-ahead bias.

**Tareas:** CIP-025 a CIP-029.

- CIP-025: SMA, EMA y RSI.
- CIP-026: MACD, Bollinger Bands y ATR.
- CIP-027: Soportes, resistencias y detección de tendencia.
- CIP-028: Casos de uso y API de análisis técnico.
- CIP-029: Suite de exactitud, ventanas, datos insuficientes y no-look-ahead.

**Dependencias:** Iteración 2.

**Criterios de aceptación:** cálculos fuera de HTTP/UI, resultados contrastados con fixtures conocidos, manejo explícito de warm-up y sin uso de datos futuros.

**Pruebas necesarias:** unidades numéricas, propiedades temporales, integración API y visualización.

**Resultado esperado:** indicadores confiables y trazables para dashboard y estrategias.

### Iteración 4 — News Intelligence

**Objetivo:** obtener y normalizar noticias legalmente utilizables.

**Tareas:** CIP-030 a CIP-033.

- CIP-030: Evaluación documentada de fuentes, licencias, límites y autenticación.
- CIP-031: Contrato de proveedor y primer adaptador de noticias.
- CIP-032: Normalización, clasificación por activo y deduplicación.
- CIP-033: Persistencia, historial y API de noticias.

**Dependencias:** CIP-004, CIP-008 a CIP-010.

**Criterios de aceptación:** procedencia y fecha conservadas; términos del proveedor documentados; deduplicación idempotente; fallos externos controlados.

**Pruebas necesarias:** adaptador simulado, normalización, deduplicación, integración DB y API.

**Resultado esperado:** corpus histórico con procedencia verificable.

### Iteración 5 — Sentiment Analysis

**Objetivo:** clasificar y agregar sentimiento sin confundirlo con predicción.

**Tareas:** CIP-034 a CIP-037.

- CIP-034: Contrato de clasificador y baseline Positive/Negative/Neutral.
- CIP-035: Asociación de activos y detección de eventos relevantes.
- CIP-036: Agregación temporal y comparación con mercado.
- CIP-037: Evaluación del clasificador, limitaciones y monitoreo de calidad.

**Dependencias:** Iteraciones 2 y 4.

**Criterios de aceptación:** versión del modelo y fuente registradas; métricas de evaluación; agregados reproducibles; comunicación explícita de incertidumbre.

**Pruebas necesarias:** dataset etiquetado, unidades, integración temporal y controles de fuga de información.

**Resultado esperado:** sentimiento medible y auditable.

### Iteración 6 — AI Intelligence Engine

**Objetivo:** generar interpretaciones locales con datos estructurados y trazables.

**Tareas:** CIP-038 a CIP-041.

- CIP-038: Contrato de proveedor LLM y Ollama Adapter intercambiable.
- CIP-039: Context builder, citas, validación de salida y guardrails.
- CIP-040: Resúmenes, explicaciones e informes de escenarios y riesgos.
- CIP-041: Evaluación de hardware, privacidad, calidad y degradación sin IA.

**Dependencias:** CIP-005, Iteraciones 3 a 5.

**Criterios de aceptación:** Ollama opcional; sin acceso a secretos ni mutaciones financieras; cada afirmación factual se vincula a datos de entrada; timeouts y fallo degradado.

**Pruebas necesarias:** proveedor falso, validación de prompts/salidas, casos de alucinación y prueba local condicionada al hardware.

**Resultado esperado:** explicaciones contextualizadas que no controlan el sistema.

### Iteración 7 — Signal Engine

**Objetivo:** detectar oportunidades mediante reglas configurables y explicables.

**Tareas:** CIP-042 a CIP-045.

- CIP-042: Contratos de estrategia y motor de reglas.
- CIP-043: Modelo y ciclo de vida de señal.
- CIP-044: Confianza explícita, riesgos, stop y take profit teóricos.
- CIP-045: Pruebas deterministas y trazabilidad de señales.

**Dependencias:** Iteraciones 2, 3 y, para reglas contextuales, 4 a 6.

**Criterios de aceptación:** condiciones reproducibles; precio de referencia y temporalidad; no se usan porcentajes arbitrarios como probabilidades; ninguna señal ejecuta órdenes.

**Pruebas necesarias:** fixtures históricos, límites, invalidación y no-look-ahead.

**Resultado esperado:** señales auditables para investigación.

### Iteración 8 — Backtesting Engine

**Objetivo:** evaluar estrategias de forma temporalmente correcta y realista.

**Tareas:** CIP-046 a CIP-050.

- CIP-046: Motor de eventos, capital y posiciones.
- CIP-047: Entradas, salidas, stop, take profit, comisiones y slippage.
- CIP-048: Operaciones, equity curve, drawdown, win rate, profit factor y expectancy.
- CIP-049: Splits development/validation/out-of-sample y controles de sesgo.
- CIP-050: Comparación de estrategias y reporte API/UI.

**Dependencias:** Iteraciones 2, 3 y 7.

**Criterios de aceptación:** reloj simulado monotónico; costos configurables; resultados reproducibles; datasets separados; ninguna información futura disponible para una decisión.

**Pruebas necesarias:** escenarios manualmente calculados, propiedades contables, regresión y pruebas anti-look-ahead.

**Resultado esperado:** evaluación confiable, no promesa de rendimiento futuro.

### Iteración 9 — Paper Trading

**Objetivo:** simular operaciones persistentes sin dinero real.

**Tareas:** CIP-051 a CIP-054.

- CIP-051: Cuenta, cartera y órdenes simuladas.
- CIP-052: Entradas, salidas, PnL, comisiones y slippage.
- CIP-053: Seguimiento y comparación de estrategias.
- CIP-054: Persistencia, API y dashboard de operaciones.

**Dependencias:** Iteraciones 2, 7 y 8.

**Criterios de aceptación:** ejecución explícitamente simulada; contabilidad consistente; operaciones abiertas/cerradas e historial; reinicios no pierden estado.

**Pruebas necesarias:** invariantes contables, integración DB, API y flujos UI.

**Resultado esperado:** validación prospectiva de estrategias sin capital real.

### Iteración 10 — Operación y calidad V1

**Objetivo:** cerrar V1 con capacidad operativa y recuperación demostrada.

**Tareas:** CIP-055 a CIP-057.

- CIP-055: Métricas, trazas, alertas y dashboards operativos.
- CIP-056: Backups PostgreSQL y prueba de restauración.
- CIP-057: Seguridad, rendimiento, despliegue y runbooks.

**Dependencias:** todas las iteraciones V1.

**Criterios de aceptación:** SLO iniciales, alertas accionables, restauración probada, análisis de dependencias, pruebas de carga relevantes y documentación de incidentes/despliegue.

**Pruebas necesarias:** restauración, smoke tests, carga, escaneo y simulacro de fallo.

**Resultado esperado:** V1 desplegable y operable.

## Fase V2 — Automated Trading Platform

### Iteración 11 — Integración autenticada segura

- CIP-058: Exchange Adapter autenticado y gestión de secretos con mínimo privilegio.

**Dependencias:** V1 validada.

**Aceptación:** sin permisos de retiro, restricciones IP cuando existan, credenciales fuera del repositorio y fuera de IA, testnet primero.

### Iteración 12 — Risk Manager independiente

- CIP-059: Contrato y servicio independiente de autorización de riesgo.
- CIP-061: Límites de capital, pérdida, drawdown, posiciones, kill switch y circuit breakers.

**Dependencias:** CIP-058 y métricas de paper trading.

**Aceptación:** comportamiento fail-closed, determinista, auditable y no omisible por estrategia o IA.

### Iteración 13 — Execution Engine

- CIP-060: Gestión de órdenes, fills, posiciones y reconciliación.
- CIP-062: Auditoría y aprobación obligatoria paper-to-live.

**Dependencias:** Iteración 12.

**Aceptación:** solo acepta instrucciones autorizadas por Risk Manager; idempotencia y reconciliación; trading real deshabilitado por defecto; sin apalancamiento inicial.

### Iteración 14 — Despliegue gradual V2

- CIP-063: Validación testnet, canary de capital limitado y procedimiento de rollback.

**Dependencias:** Iteración 13 y aprobación humana explícita.

**Aceptación:** criterios de promoción documentados, kill switch probado, capital segregado, monitoreo y rollback operativo.

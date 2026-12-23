# CIP — Implementation Checklist

## Reglas de estado

- `[ ]` **Pendiente:** no iniciada o sin implementación verificable.
- `[ ]` **En progreso:** existe trabajo parcial, pero no cumple todos los criterios.
- `[x]` **Completada:** satisface criterios y tiene evidencia verificable.

El porcentaje se calcula únicamente con tareas `[x]`. Estado actual: **8/63 = 12.70%**.

## Iteración 1 — Fundación formal y operativa

### [x] CIP-001 — Inicialización y gobierno del repositorio Git
- **Estado:** Completada.
- **Criterios de aceptación:** repositorio Git inicializado; `.gitignore` validado; política de ramas/commits y protección de secretos documentada.
- **Dependencias:** ninguna.
- **Evidencia/pruebas:** `main` está sincronizada con `origin/main` en `https://github.com/AlejandroHR14/cip.git`; `git ls-remote` respondió; exclusiones verificadas con `git check-ignore`; política documentada en `CONTRIBUTING.md`.

### [x] CIP-002 — Backend FastAPI base y liveness
- **Estado:** Completada.
- **Criterios de aceptación:** Python 3.12; configuración por entorno sin secretos inseguros; API v1 y liveness; pytest ejecutado.
- **Dependencias:** CIP-001.
- **Evidencia/pruebas:** Python 3.12.10 fijado; default de contraseña eliminado; `uv run pytest -q` resultó `1 passed` con una advertencia de deprecación; liveness respondió en contenedor.

### [x] CIP-003 — Frontend React/Vite base y conectividad
- **Estado:** Completada.
- **Criterios de aceptación:** React/TypeScript estricto; pantalla base; consulta de liveness; build de producción exitoso.
- **Dependencias:** CIP-002.
- **Evidencia/pruebas:** Node.js 22.22.0; `npm ci`, `npm run build` y `npm audit` exitosos; API respondió mediante Nginx en `127.0.0.1:8080/api/v1/health`. Tests frontend siguen bajo CIP-009.

### [x] CIP-004 — PostgreSQL y Redis en Docker Compose
- **Estado:** Completada.
- **Criterios de aceptación:** servicios con persistencia y healthchecks; configuración Compose válida; conectividad real desde backend.
- **Dependencias:** CIP-001.
- **Evidencia/pruebas:** engine SQLAlchemy async y cliente Redis viven en el lifespan; `uv run pytest -q -m integration` resultó `1 passed`; `/api/v1/ready` devolvió `database=ok` y `cache=ok`; el cierre registró `infrastructure.closed`; un probe de volumen sobrevivió a `docker compose down`.

### [ ] CIP-005 — Ollama opcional mediante profile
- **Estado:** En progreso.
- **Criterios de aceptación:** servicio no requerido por el stack base; acceso restringido; hardware evaluado antes de instalar modelos; arranque comprobado.
- **Dependencias:** CIP-004.
- **Evidencia/pruebas:** profile `ai` y bind loopback presentes; `docker compose ps ollama` quedó vacío durante el arranque base. No se inició ni se instaló un modelo por decisión explícita.

### [x] CIP-006 — Fuente de verdad documental y ADR
- **Estado:** Completada.
- **Criterios de aceptación:** overview, roadmap, checklist, arquitectura, log, status y ADR versionados y coherentes.
- **Dependencias:** ninguna.
- **Evidencia/pruebas:** documentos bajo `docs/` creados; 63 IDs contrastados entre roadmap/checklist, enlaces revisados, linter sin errores y revisión independiente de consistencia aplicada el 2026-12-22.

### [x] CIP-007 — Logging estructurado y request ID
- **Estado:** Completada.
- **Criterios de aceptación:** logs JSON configurables; request/correlation ID; secretos y payloads sensibles filtrados; pruebas.
- **Dependencias:** CIP-002.
- **Evidencia/pruebas:** formatter JSON con `LOG_LEVEL`; middleware `X-Request-ID`; tests de generación, preservación, rechazo de IDs inseguros y redacción; logs Docker mostraron `request_id` y ningún secreto.

### [x] CIP-008 — Excepciones centralizadas y errores API
- **Estado:** Completada.
- **Criterios de aceptación:** taxonomía de errores; handlers FastAPI; respuesta estable y sin detalles internos; pruebas.
- **Dependencias:** CIP-002.
- **Evidencia/pruebas:** envelope ADR-009; tests 404/409/422/500; 404 real devolvió `NOT_FOUND` con `request_id`; validación omitió el valor de entrada; 500 ocultó el mensaje interno.

### [ ] CIP-009 — Toolchain reproducible y CI
- **Estado:** En progreso.
- **Criterios de aceptación:** Python 3.12 y Node 22 fijados; lockfiles; dependencias runtime/dev separadas; lint, tipado, tests y builds en CI.
- **Dependencias:** CIP-001 a CIP-003.
- **Evidencia/pruebas:** Ruff, mypy strict, ESLint, Prettier, Vitest (3 tests) y workflow `.github/workflows/ci.yml` existen y pasaron en local. CI de GitHub aún no está verde: el primer run falló porque `setup-python` no encontró 3.12.10 en Ubuntu 26.04. No se marca completada hasta un run verde.

### [x] CIP-010 — Seguridad, readiness y operación local
- **Estado:** Completada.
- **Criterios de aceptación:** liveness/readiness separados; healthchecks de app; bind de red documentado; secretos sin defaults inseguros; runbook local.
- **Dependencias:** CIP-002, CIP-004, CIP-007 a CIP-009.
- **Evidencia/pruebas:** `/health` permaneció 200 con Redis o PostgreSQL en pausa; `/ready` devolvió 503 y recuperó 200; Compose usa readiness; runbook actualizado. CIP-009 sigue abierto, pero los criterios propios de CIP-010 quedaron verificados. El orden de dependencia del checklist no impide validar readiness una vez CIP-004/007/008 existen.

## Iteración 2A — REST histórico y persistencia

### [ ] CIP-011 — Contrato de proveedor de mercado
- **Estado:** Pendiente.
- **Criterios de aceptación:** puerto async independiente de exchange/HTTP; tipos de dominio para símbolo, temporalidad, precio y vela.
- **Dependencias:** CIP-006, CIP-008 a CIP-010.
- **Evidencia/pruebas:** no implementado; requiere unidades con proveedor falso.

### [ ] CIP-012 — Binance REST Adapter público para precios
- **Estado:** Pendiente.
- **Criterios de aceptación:** endpoints públicos; timeouts, límites, retries acotados y mapeo de errores; sin API key.
- **Dependencias:** CIP-011.
- **Evidencia/pruebas:** no implementado; requiere respuestas HTTP simuladas.

### [ ] CIP-013 — Histórico OHLCV inicial
- **Estado:** Pendiente.
- **Criterios de aceptación:** BTC/USDT y ETH/USDT; 1m, 5m, 15m, 1h, 4h y 1d; paginación y orden temporal.
- **Dependencias:** CIP-012, CIP-014.
- **Evidencia/pruebas:** no implementado; requiere fixtures de Binance y validación pública controlada.

### [ ] CIP-014 — Modelo y validación de velas
- **Estado:** Pendiente.
- **Criterios de aceptación:** invariantes OHLCV, timestamps UTC, intervalos válidos y estado abierto/cerrado.
- **Dependencias:** CIP-011.
- **Evidencia/pruebas:** no implementado; requiere unidades de límites y datos inválidos.

### [ ] CIP-015 — Persistencia PostgreSQL y Alembic
- **Estado:** Pendiente.
- **Criterios de aceptación:** SQLAlchemy 2 async; migración reproducible; repositorio de velas desacoplado del dominio; índices justificados.
- **Dependencias:** CIP-004, CIP-014.
- **Evidencia/pruebas:** dependencias declaradas pero sin engine, sesión, modelos ni migraciones.

### [ ] CIP-016 — Idempotencia y prevención de duplicados
- **Estado:** Pendiente.
- **Criterios de aceptación:** clave única por proveedor/símbolo/temporalidad/apertura; upsert seguro; reingestión sin duplicados.
- **Dependencias:** CIP-015.
- **Evidencia/pruebas:** no implementado; requiere prueba de concurrencia e integración DB.

## Iteración 2B — Streaming y resiliencia

### [ ] CIP-017 — Binance WebSocket Adapter público
- **Estado:** Pendiente.
- **Criterios de aceptación:** suscripciones tipadas; eventos normalizados; ciclo de vida cancelable; sin credenciales.
- **Dependencias:** CIP-011, CIP-014.
- **Evidencia/pruebas:** no implementado; requiere stream simulado.

### [ ] CIP-018 — Reconexión, resuscripción y resincronización
- **Estado:** Pendiente.
- **Criterios de aceptación:** backoff con jitter; límites; resuscripción; REST backfill de huecos; estado observable.
- **Dependencias:** CIP-013, CIP-017.
- **Evidencia/pruebas:** no implementado; requiere secuencias de desconexión deterministas.

### [ ] CIP-019 — Caso de uso de ingestión
- **Estado:** Pendiente.
- **Criterios de aceptación:** orquesta proveedor y repositorio; persiste solo cierres; arranque/parada limpios; no contiene FastAPI.
- **Dependencias:** CIP-016 a CIP-018.
- **Evidencia/pruebas:** no implementado; requiere unidades e integración.

### [ ] CIP-020 — API v1 de precios y velas
- **Estado:** Pendiente.
- **Criterios de aceptación:** contratos claros; validación de símbolo/intervalo/rango; paginación y errores estables.
- **Dependencias:** CIP-019, CIP-008.
- **Evidencia/pruebas:** no implementado; requiere tests de contrato HTTP.

### [ ] CIP-021 — Integración y resiliencia de Market Data
- **Estado:** Pendiente.
- **Criterios de aceptación:** REST, stream y DB validados juntos; interrupciones no corrompen ni duplican; proveedor real probado de forma acotada.
- **Dependencias:** CIP-011 a CIP-020.
- **Evidencia/pruebas:** no implementado.

## Iteración 2C — Primer dashboard de datos reales

### [ ] CIP-022 — Resumen y watchlist
- **Estado:** Pendiente.
- **Criterios de aceptación:** BTC/USDT y ETH/USDT con precio, variación y volumen reales; estados loading/empty/error.
- **Dependencias:** CIP-020, CIP-021.
- **Evidencia/pruebas:** no implementado; requiere pruebas de cliente y componentes.

### [ ] CIP-023 — Gráfico OHLCV
- **Estado:** Pendiente.
- **Criterios de aceptación:** TradingView Lightweight Charts; velas reales ordenadas; resize y cleanup correctos.
- **Dependencias:** CIP-020, CIP-022.
- **Evidencia/pruebas:** no implementado; librería todavía ausente.

### [ ] CIP-024 — Temporalidad, volumen y conexión
- **Estado:** Pendiente.
- **Criterios de aceptación:** selector de intervalos; volumen; estado live/reconnecting/stale; zona horaria explícita.
- **Dependencias:** CIP-017 a CIP-023.
- **Evidencia/pruebas:** no implementado; requiere componentes y validación end-to-end.

## Iteración 3 — Technical Analysis

### [ ] CIP-025 — SMA, EMA y RSI
- **Estado:** Pendiente.
- **Criterios de aceptación:** funciones puras tipadas; warm-up explícito; parámetros validados; resultados conocidos.
- **Dependencias:** CIP-014, CIP-020.
- **Evidencia/pruebas:** no implementado; requiere fixtures numéricos.

### [ ] CIP-026 — MACD, Bollinger Bands y ATR
- **Estado:** Pendiente.
- **Criterios de aceptación:** funciones puras, ventanas correctas, valores iniciales documentados y datos insuficientes controlados.
- **Dependencias:** CIP-025.
- **Evidencia/pruebas:** no implementado; requiere fixtures numéricos.

### [ ] CIP-027 — Soportes, resistencias y tendencia
- **Estado:** Pendiente.
- **Criterios de aceptación:** algoritmo y parámetros explícitos; resultados reproducibles; ninguna confirmación futura.
- **Dependencias:** CIP-025, CIP-026.
- **Evidencia/pruebas:** no implementado; requiere escenarios sintéticos e históricos.

### [ ] CIP-028 — Casos de uso y API técnica
- **Estado:** Pendiente.
- **Criterios de aceptación:** cálculo fuera de HTTP; consultas por activo/intervalo/rango; respuesta versionada.
- **Dependencias:** CIP-025 a CIP-027.
- **Evidencia/pruebas:** no implementado; requiere tests de aplicación y contrato.

### [ ] CIP-029 — Exactitud y controles no-look-ahead
- **Estado:** Pendiente.
- **Criterios de aceptación:** cada indicador cubre exactitud, warm-up, datos insuficientes y prefijos temporales invariantes.
- **Dependencias:** CIP-025 a CIP-028.
- **Evidencia/pruebas:** no implementado.

## Iteración 4 — News Intelligence

### [ ] CIP-030 — Due diligence de fuentes
- **Estado:** Pendiente.
- **Criterios de aceptación:** disponibilidad, límites, autenticación, licencia, retención y atribución documentadas antes de integrar.
- **Dependencias:** CIP-006.
- **Evidencia/pruebas:** no realizado.

### [ ] CIP-031 — Contrato y primer proveedor de noticias
- **Estado:** Pendiente.
- **Criterios de aceptación:** puerto independiente; adaptador con timeout/rate limit; fuente aprobada por CIP-030.
- **Dependencias:** CIP-030, CIP-008.
- **Evidencia/pruebas:** no implementado; requiere respuestas simuladas.

### [ ] CIP-032 — Normalización, activos y deduplicación
- **Estado:** Pendiente.
- **Criterios de aceptación:** URL/fuente/fecha preservadas; clasificación de activos explicable; dedupe idempotente.
- **Dependencias:** CIP-031.
- **Evidencia/pruebas:** no implementado; requiere corpus de fixtures.

### [ ] CIP-033 — Persistencia, historial y API de noticias
- **Estado:** Pendiente.
- **Criterios de aceptación:** esquema/migración; filtros por activo, fuente y fecha; paginación.
- **Dependencias:** CIP-015, CIP-032.
- **Evidencia/pruebas:** no implementado; requiere integración DB y API.

## Iteración 5 — Sentiment Analysis

### [ ] CIP-034 — Clasificador de sentimiento base
- **Estado:** Pendiente.
- **Criterios de aceptación:** contrato reemplazable; Positive/Negative/Neutral; versión y salida reproducibles.
- **Dependencias:** CIP-032.
- **Evidencia/pruebas:** no implementado; requiere dataset etiquetado.

### [ ] CIP-035 — Activos y eventos relevantes
- **Estado:** Pendiente.
- **Criterios de aceptación:** asociaciones con evidencia; eventos tipados; manejo de ambigüedad.
- **Dependencias:** CIP-034.
- **Evidencia/pruebas:** no implementado; requiere casos etiquetados.

### [ ] CIP-036 — Agregación temporal y comparación
- **Estado:** Pendiente.
- **Criterios de aceptación:** agregados reproducibles por activo/ventana; comparación temporal con mercado sin fuga futura.
- **Dependencias:** CIP-021, CIP-033 a CIP-035.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-037 — Evaluación y monitoreo de calidad
- **Estado:** Pendiente.
- **Criterios de aceptación:** métricas por clase; conjunto de evaluación separado; limitaciones visibles; drift monitoreable.
- **Dependencias:** CIP-034 a CIP-036.
- **Evidencia/pruebas:** no implementado.

## Iteración 6 — AI Intelligence

### [ ] CIP-038 — Contrato LLM y Ollama Adapter
- **Estado:** Pendiente.
- **Criterios de aceptación:** proveedor intercambiable; timeouts/cancelación; Ollama opcional; sin secretos.
- **Dependencias:** CIP-005, CIP-008.
- **Evidencia/pruebas:** no implementado; requiere proveedor falso.

### [ ] CIP-039 — Contexto, citas y guardrails
- **Estado:** Pendiente.
- **Criterios de aceptación:** entrada estructurada; procedencia; validación de salida; rechazo de acciones financieras y datos inventados.
- **Dependencias:** CIP-038.
- **Evidencia/pruebas:** no implementado; requiere pruebas adversariales.

### [ ] CIP-040 — Resúmenes, explicaciones e informes
- **Estado:** Pendiente.
- **Criterios de aceptación:** noticias, indicadores, escenarios y riesgos enlazados a evidencia; salida claramente no financiera.
- **Dependencias:** CIP-029, CIP-033, CIP-037 a CIP-039.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-041 — Evaluación de hardware, privacidad y calidad
- **Estado:** Pendiente.
- **Criterios de aceptación:** benchmark local; modelo justificado; degradación sin LLM; evaluación y límites documentados.
- **Dependencias:** CIP-038 a CIP-040.
- **Evidencia/pruebas:** no evaluado; no se descargaron modelos.

## Iteración 7 — Signal Engine

### [ ] CIP-042 — Contratos de estrategia y reglas
- **Estado:** Pendiente.
- **Criterios de aceptación:** reglas configurables, deterministas y versionadas; entradas inmutables.
- **Dependencias:** CIP-029.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-043 — Modelo y ciclo de vida de señal
- **Estado:** Pendiente.
- **Criterios de aceptación:** activo, temporalidad, dirección, condiciones, indicadores, riesgos, referencia, stop/take profit, fecha y estado.
- **Dependencias:** CIP-042.
- **Evidencia/pruebas:** no implementado; requiere migración y unidades.

### [ ] CIP-044 — Confianza y riesgo explícitos
- **Estado:** Pendiente.
- **Criterios de aceptación:** score derivado de reglas/métricas documentadas; no se presenta como probabilidad sin calibración.
- **Dependencias:** CIP-043.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-045 — Trazabilidad y pruebas de señales
- **Estado:** Pendiente.
- **Criterios de aceptación:** señal reproducible desde inputs/versiones; no-look-ahead; ninguna ruta de ejecución.
- **Dependencias:** CIP-042 a CIP-044.
- **Evidencia/pruebas:** no implementado.

## Iteración 8 — Backtesting

### [ ] CIP-046 — Motor de eventos, capital y posiciones
- **Estado:** Pendiente.
- **Criterios de aceptación:** reloj monotónico; capital configurable; posiciones y órdenes simuladas deterministas.
- **Dependencias:** CIP-021, CIP-045.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-047 — Entradas, salidas y costos
- **Estado:** Pendiente.
- **Criterios de aceptación:** stop, take profit, comisiones y slippage configurables; política de fills explícita.
- **Dependencias:** CIP-046.
- **Evidencia/pruebas:** no implementado; requiere escenarios calculados manualmente.

### [ ] CIP-048 — Resultados y métricas
- **Estado:** Pendiente.
- **Criterios de aceptación:** operaciones, equity, drawdown, win rate, profit factor y expectancy correctos.
- **Dependencias:** CIP-047.
- **Evidencia/pruebas:** no implementado; requiere invariantes contables.

### [ ] CIP-049 — Splits y controles de sesgo
- **Estado:** Pendiente.
- **Criterios de aceptación:** development/validation/out-of-sample; controles de look-ahead y survivorship cuando aplique.
- **Dependencias:** CIP-046 a CIP-048.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-050 — Comparación y reporte
- **Estado:** Pendiente.
- **Criterios de aceptación:** estrategias comparables bajo igual dataset/costos; API/UI con supuestos y limitaciones.
- **Dependencias:** CIP-048, CIP-049.
- **Evidencia/pruebas:** no implementado.

## Iteración 9 — Paper Trading

### [ ] CIP-051 — Cuenta, cartera y órdenes simuladas
- **Estado:** Pendiente.
- **Criterios de aceptación:** separación inequívoca de live; saldo y posiciones consistentes; órdenes simuladas tipadas.
- **Dependencias:** CIP-046, CIP-047.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-052 — Operaciones, PnL y costos
- **Estado:** Pendiente.
- **Criterios de aceptación:** aperturas/cierres; PnL realizado/no realizado; comisiones y slippage.
- **Dependencias:** CIP-051.
- **Evidencia/pruebas:** no implementado; requiere pruebas contables.

### [ ] CIP-053 — Seguimiento de estrategias
- **Estado:** Pendiente.
- **Criterios de aceptación:** atribución por estrategia/version; comparación sin mezclar capital ni periodos.
- **Dependencias:** CIP-045, CIP-052.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-054 — Persistencia, API y dashboard paper
- **Estado:** Pendiente.
- **Criterios de aceptación:** estado recuperable tras reinicio; abiertas/cerradas e historial; UI marcada como simulación.
- **Dependencias:** CIP-051 a CIP-053.
- **Evidencia/pruebas:** no implementado; requiere DB, API y E2E.

## Iteración 10 — Operación y calidad V1

### [ ] CIP-055 — Métricas, trazas y alertas
- **Estado:** Pendiente.
- **Criterios de aceptación:** métricas técnicas/de negocio; SLO inicial; alertas accionables; secretos filtrados.
- **Dependencias:** CIP-007 y módulos V1.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-056 — Backup y restauración
- **Estado:** Pendiente.
- **Criterios de aceptación:** backup PostgreSQL automatizable; retención; restauración probada y documentada.
- **Dependencias:** CIP-015 y esquemas V1.
- **Evidencia/pruebas:** no implementado.

### [ ] CIP-057 — Seguridad, rendimiento y despliegue
- **Estado:** Pendiente.
- **Criterios de aceptación:** escaneo de dependencias/secretos; carga relevante; HTTPS/reverse proxy; runbooks de despliegue e incidentes.
- **Dependencias:** V1 completa.
- **Evidencia/pruebas:** no implementado.

## V2 — Automated Trading Platform

### [ ] CIP-058 — Exchange autenticado y secretos
- **Estado:** Pendiente.
- **Criterios de aceptación:** V1 aprobada; testnet; mínimo privilegio; sin retiro; IP restrictions; secretos fuera de Git/IA.
- **Dependencias:** CIP-057.
- **Evidencia/pruebas:** fuera del alcance V1; no implementado.

### [ ] CIP-059 — Risk Manager independiente
- **Estado:** Pendiente.
- **Criterios de aceptación:** contrato determinista, auditable y fail-closed; estrategia/IA no pueden omitirlo.
- **Dependencias:** CIP-058.
- **Evidencia/pruebas:** fuera del alcance V1; no implementado.

### [ ] CIP-060 — Execution Engine
- **Estado:** Pendiente.
- **Criterios de aceptación:** órdenes, fills, posiciones, idempotencia y reconciliación; solo acepta autorización de riesgo.
- **Dependencias:** CIP-059, CIP-061.
- **Evidencia/pruebas:** fuera del alcance V1; no implementado.

### [ ] CIP-061 — Salvaguardas financieras
- **Estado:** Pendiente.
- **Criterios de aceptación:** límites de capital/pérdida/drawdown/posiciones; kill switch y circuit breakers independientes.
- **Dependencias:** CIP-059.
- **Evidencia/pruebas:** fuera del alcance V1; no implementado.

### [ ] CIP-062 — Aprobación paper-to-live y auditoría
- **Estado:** Pendiente.
- **Criterios de aceptación:** evidencia de paper trading; aprobación humana; audit log inmutable; live deshabilitado por defecto.
- **Dependencias:** CIP-054, CIP-060, CIP-061.
- **Evidencia/pruebas:** fuera del alcance V1; no implementado.

### [ ] CIP-063 — Testnet, canary y rollback
- **Estado:** Pendiente.
- **Criterios de aceptación:** promoción por etapas; capital segregado; kill switch probado; rollback y monitoreo operativos.
- **Dependencias:** CIP-062.
- **Evidencia/pruebas:** fuera del alcance V1; no implementado.

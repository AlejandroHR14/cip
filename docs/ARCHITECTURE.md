# CIP — Architecture

## 1. Estilo arquitectónico

CIP adopta un **monolito modular**. El backend se despliega inicialmente como un proceso FastAPI, pero cada capacidad de negocio conserva límites internos. Esta decisión reduce complejidad operativa mientras el dominio evoluciona y permite separar workers o servicios solo cuando métricas reales lo justifiquen.

La arquitectura se inspira en Clean Architecture sin exigir capas o clases vacías. Se crea una abstracción cuando protege al dominio de un detalle externo, facilita una prueba relevante o permite una sustitución prevista.

## 2. Estado actual

La implementación actual es una fundación, no el monolito modular completo:

- `backend/app/main.py`: factory FastAPI, CORS, middleware de request ID y handlers de error.
- `backend/app/core/`: configuración, logging JSON, lifespan y recursos PostgreSQL/Redis.
- `backend/app/api/routes/health.py`: liveness `/health` y readiness `/ready`.
- `frontend/src/App.tsx`: pantalla fundacional y consulta de liveness.
- `frontend/nginx.conf`: SPA, proxy same-origin y reenvío de `X-Request-ID`.
- `docker-compose.yml`: PostgreSQL, Redis, backend, frontend y Ollama opcional.
- `backend/pyproject.toml` + `backend/uv.lock`: dependencias Python 3.12 reproducibles.
- `frontend/package.json` + `frontend/package-lock.json`: dependencias Node.js 22 reproducibles.
- `.github/workflows/ci.yml`: quality gates e integración PostgreSQL/Redis.

El backend ya abre conexiones administradas a PostgreSQL y Redis. HTTPX está disponible para futuras integraciones. Ollama sigue desconectado. No existen todavía módulos de dominio de mercado, migraciones, repositorios de velas, workers ni datos de mercado.

## 3. Estructura objetivo evolutiva

```text
backend/app/
  core/                         # configuración, logging y composición transversal
  api/                          # composición HTTP y contratos compartidos
  modules/
    market_data/
      domain/                   # entidades, value objects y reglas puras
      application/              # casos de uso y puertos requeridos
      infrastructure/           # Binance, SQLAlchemy y WebSocket adapters
      presentation/             # routers y esquemas HTTP
    technical_analysis/
    news_intelligence/
    sentiment_analysis/
    ai_intelligence/
    signal_engine/
    backtesting/
    paper_trading/
    risk_management/            # reservado; V2 para autorización real
    execution/                  # reservado; V2 y deshabilitado por defecto
  shared/                       # solo conceptos realmente compartidos
```

No se deben crear todas las carpetas anticipadamente. Cada módulo aparece con su primera funcionalidad vertical.

El frontend evolucionará por funcionalidades:

```text
frontend/src/
  app/                          # composición, routing y providers
  features/                     # market, analysis, news, signals, paper trading
  shared/                       # cliente API, componentes y utilidades reutilizadas
```

## 4. Regla de dependencias

El flujo permitido es:

`presentation -> application -> domain`

`infrastructure -> application/domain`

La composición conecta implementaciones de infraestructura con puertos de aplicación. En consecuencia:

- `domain` no importa FastAPI, SQLAlchemy, HTTPX, Redis, Binance, Ollama ni React.
- `application` no instancia proveedores externos ni sesiones globales.
- `presentation` valida/transfiere datos y llama casos de uso; no calcula indicadores ni reglas.
- `infrastructure` traduce detalles externos a tipos internos.
- React consume contratos HTTP y presenta estado; no decide señales ni calcula resultados financieros autoritativos.

## 5. Módulos y responsabilidades

### Platform/Core

Configuración, composición, logging estructurado, request ID, manejo de errores, liveness y readiness. No absorbe lógica específica de otros módulos.

### Market Data

Obtiene precio y OHLCV, normaliza símbolos/intervalos, valida velas, persiste cierres, mantiene streams y repara huecos. Define puertos de proveedor y repositorio independientes de Binance y PostgreSQL.

### Technical Analysis

Calcula indicadores, soportes, resistencias y tendencias a partir de series cerradas. Sus funciones deben ser deterministas y no acceder a datos futuros.

### News Intelligence

Consulta fuentes aprobadas, preserva procedencia/licencia, normaliza, relaciona activos, deduplica y conserva historial.

### Sentiment Analysis

Clasifica y agrega sentimiento con modelo/versionado y métricas de evaluación. No interpreta sentimiento como predicción garantizada.

### AI Intelligence

Construye contexto estructurado, llama un proveedor LLM reemplazable y valida explicaciones con citas. No recibe secretos, no muta datos financieros y no emite instrucciones de ejecución.

### Signal Engine

Evalúa reglas versionadas y produce señales explicables con inputs, riesgos y métricas explícitas. No ejecuta operaciones.

### Backtesting

Simula estrategias sobre un reloj histórico controlado, aplica costos y produce operaciones/métricas. Impide acceso accidental a información futura.

### Paper Trading

Mantiene cuenta, órdenes y posiciones simuladas con contabilidad persistente. Debe ser inequívocamente distinto de ejecución real.

### Risk Management y Execution

Durante V1 son límites arquitectónicos documentados, no funcionalidad activa. En V2, Risk Management autoriza de forma determinista y fail-closed; Execution solo acepta decisiones autorizadas.

## 6. Comunicación entre componentes

Los flujos siguientes describen el diseño objetivo. En el estado actual existen liveness, readiness, logging, errores uniformes y conexiones de infraestructura; la ingesta y los módulos de inteligencia se implementarán en sus iteraciones.

### Consulta HTTP

1. El navegador usa rutas relativas `/api/v1/...`.
2. Vite en desarrollo o Nginx en despliegue enruta hacia FastAPI.
3. El router valida el contrato y llama un caso de uso.
4. El caso de uso opera sobre puertos.
5. Adapters de infraestructura acceden a PostgreSQL, Redis o proveedores.
6. La respuesta se convierte a un esquema API versionado.

Se prefiere acceso same-origin mediante proxy. CORS queda restringido a desarrollo o clientes explícitos.

### Ingestión de mercado

1. Un worker de aplicación solicita backfill REST.
2. El adapter Binance traduce payloads a velas de dominio.
3. Las velas se validan y persisten de forma idempotente.
4. El stream WebSocket entrega actualizaciones.
5. Solo cierres válidos se vuelven datos históricos autoritativos.
6. Tras una reconexión, REST detecta y rellena huecos antes de continuar.

Redis puede utilizarse para cache o coordinación cuando exista un caso medido. PostgreSQL sigue siendo la fuente durable.

### Inteligencia y señales

Los indicadores, noticias y sentimiento se entregan como datos estructurados. La IA produce explicaciones, no hechos nuevos. El Signal Engine consume reglas y datos validados; una salida de IA no constituye autorización.

## 7. Datos y consistencia

- Timestamps financieros se normalizan en UTC.
- Una vela se identifica como mínimo por proveedor, símbolo, intervalo y apertura.
- Restricciones de base de datos respaldan la idempotencia de aplicación.
- Migraciones Alembic son la única vía normal para evolucionar el esquema.
- Se conservan procedencia, versión de estrategia/modelo y tiempo de cálculo para auditoría.
- Backtesting y análisis histórico solo observan el prefijo temporal disponible en cada instante.

TimescaleDB no se adopta inicialmente; se evaluará con volumen, retención y planes de consulta reales.

## 8. Integraciones externas

### Binance

V1 usa únicamente endpoints públicos. El adapter aplica timeouts, rate limits, validación y traducción de errores. Los contratos internos no exponen payloads propios de Binance.

### Proveedores de noticias

Cada integración requiere evaluación previa de licencia, atribución, autenticación, retención y límites. No se hace scraping sin autorización documentada.

### Ollama

Es opcional y degradable. El provider abstrae modelo/runtime. No se descargan modelos hasta evaluar RAM, VRAM, latencia y licencia.

## 9. Seguridad

- `.env` y credenciales nunca se versionan.
- PostgreSQL, Redis y Ollama no se publican a Internet.
- Backend y frontend se publican en loopback por defecto durante desarrollo.
- Los logs no contienen secretos ni payloads sensibles.
- V1 carece de credenciales de exchange y de rutas de ejecución.
- V2 requiere mínimo privilegio, sin retiros, testnet primero y trading real deshabilitado por defecto.
- El flujo V2 siempre es propuesta -> validación -> Risk Manager -> Execution Engine.

## 10. Observabilidad y operación

Se separan:

- **Liveness:** el proceso responde.
- **Readiness:** dependencias necesarias responden dentro de timeouts.
- **Métricas:** latencia, errores, reconexiones, lag de datos, huecos, ingesta y trabajos.
- **Logs:** JSON con request/correlation ID.

Los backups no se consideran válidos hasta demostrar una restauración.

## 11. Entornos y despliegue

El entorno local primario es Windows con Python 3.12, uv, Node.js 22, npm y Docker Compose. PostgreSQL y Redis se ejecutan en contenedores; no se requieren instalaciones nativas. Los locks son entradas obligatorias de los builds.

El destino previsto es Ubuntu Server 24.04 LTS en un VPS Contabo. La topología propuesta usa un reverse proxy TLS público, frontend y backend privados/loopback, y PostgreSQL/Redis únicamente en la red Docker. Ollama permanece deshabilitado hasta evaluar hardware.

La configuración de desarrollo no se considera automáticamente apta para producción. Secrets mediante archivo/manager, readiness real, backups, observabilidad, límites de recursos y rollback pertenecen a CIP-010/CIP-057. Véanse `DEVELOPMENT_ENVIRONMENT.md` y `DEPLOYMENT_UBUNTU.md`.

## 12. Riesgos arquitectónicos actuales

1. CIP-009 sigue abierto hasta que GitHub Actions quede verde.
2. Los secretos de Compose se interpolan como variables de entorno; producción requiere hardening.
3. Los logs de Uvicorn todavía serializan `color_message` con ANSI.
4. Imágenes base y servicios todavía necesitan una política de actualización/pin para producción.
5. Ollama permanece opcional y no evaluado en hardware.

Estos riesgos no autorizan a iniciar Market Data. CIP-009 debe cerrarse antes de declarar terminada Iteración 1.

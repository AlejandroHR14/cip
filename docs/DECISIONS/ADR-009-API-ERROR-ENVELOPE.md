# ADR-009 — Contrato uniforme de errores API

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

La API de CIP crecerá con módulos de mercado, análisis y simulación. FastAPI devuelve por defecto formas distintas (`detail`) para 404, 422 y 500, y puede filtrar detalles internos.

## Problema

Clientes, logs y soporte necesitan un contrato estable. Los errores deben correlacionarse con el request ID y no exponer stack traces, SQL, rutas internas ni secretos.

## Alternativas consideradas

- Conservar el `detail` nativo de FastAPI/Starlette.
- Adoptar RFC 7807 Problem Details de inmediato.
- Definir un envelope CIP versionado y acotado.

## Decisión

Toda respuesta de error usa:

```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Resource not found",
    "request_id": "550e8400-e29b-41d4-a716-446655440000",
    "details": null
  }
}
```

Códigos iniciales: `VALIDATION_ERROR`, `NOT_FOUND`, `CONFLICT`, `DEPENDENCY_UNAVAILABLE`, `HTTP_ERROR`, `INTERNAL_ERROR`.

Las excepciones de aplicación viven en `app.core.exceptions` y no importan FastAPI. Los handlers HTTP viven en `app.api.exception_handlers`. El `request_id` coincide con el header `X-Request-ID` y con los logs JSON.

Los errores de validación incluyen solo `location`, `type` y un mensaje genérico por campo. Los 500 usan un mensaje fijo.

## Consecuencias

- El frontend y los futuros clientes pueden ramificar por `error.code`.
- El contrato es explícito y testeable, a costa de no ser RFC 7807.
- Un cambio incompatible requerirá versionar la API o un ADR que sustituya este.
- Los detalles de infraestructura quedan en logs redactados, no en el cuerpo HTTP.

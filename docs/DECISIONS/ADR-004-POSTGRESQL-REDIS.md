# ADR-004 — PostgreSQL y Redis

**Estado:** Aceptada  
**Fecha:** 2026-12-22

## Contexto

CIP necesita conservar datos históricos y estado transaccional, además de cache, coordinación o mensajería efímera.

## Problema

Un único almacén para todas las responsabilidades puede comprometer durabilidad o añadir complejidad innecesaria.

## Alternativas consideradas

- Solo PostgreSQL.
- PostgreSQL con TimescaleDB desde el inicio.
- PostgreSQL para durabilidad y Redis para necesidades efímeras.

## Decisión

Usar PostgreSQL como fuente durable y Redis solo para cache, coordinación o mensajería con un caso de uso concreto. SQLAlchemy 2 y Alembic gestionarán acceso y evolución de esquema cuando CIP-015 implemente persistencia; Alembic aún no es una dependencia instalada.

## Consecuencias

- Los datos autoritativos no dependen de Redis.
- Se operan dos servicios y readiness debe distinguirlos.
- TimescaleDB se evaluará con volumen y consultas medidos.
- Backups y restauración se centran inicialmente en PostgreSQL.

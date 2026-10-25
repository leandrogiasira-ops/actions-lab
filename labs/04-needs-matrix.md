# Lab 04 — Dependencias, condiciones y matrices

## Objetivo
Diseñar jobs paralelos y secuenciales.

## Tareas
1. Separar lint y tests en jobs independientes.
2. Crear un job `package` que dependa de que ambos terminen correctamente.
3. Ejecutar pruebas con Python 3.11 y 3.12 mediante `strategy.matrix`.
4. Añadir `timeout-minutes`.
5. Explicar cuándo convendría usar `always()` y cuándo sería peligroso.

## Extensión
Usar `concurrency` para cancelar ejecuciones antiguas de la misma rama, evaluando el efecto sobre despliegues.

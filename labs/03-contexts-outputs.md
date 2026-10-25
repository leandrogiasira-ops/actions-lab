# Lab 03 — Contextos, variables y outputs

## Objetivo
Usar metadatos de GitHub Actions y transmitir valores entre steps.

## Tareas
1. Imprimir `github.event_name`, `github.ref` y `github.actor` (no imprimir el contexto completo).
2. Definir una variable `APP_NAME`.
3. Crear un step con `id: metadata` que escriba `version=0.1.0` en `$GITHUB_OUTPUT`.
4. Consumir el output en un step posterior.
5. Extensión: exponer el output de un job y consumirlo desde otro job mediante `needs`.

## Criterio
La estudiante debe distinguir `env`, `vars`, `secrets` y `outputs`.

# Lab 08 — Troubleshooting y reto integrador

## Reto
Construye un pipeline con:
- CI en pull requests y push a `main`.
- Lint y pruebas en matriz Python 3.11/3.12.
- Empaquetado solo tras validaciones exitosas.
- Artefacto versionado y reporte de pruebas.
- Publicación simulada al crear un tag `v*`.
- Permisos mínimos.
- Resumen de ejecución y documentación del flujo.

## Debugging
El instructor debe introducir al menos tres defectos:
- Una condición `if` incorrecta.
- Un output con ID o nombre equivocado.
- Un job sin dependencia `needs`.
- Opcional: permiso insuficiente o ruta incorrecta.

## Entregables
1. Workflow funcionando.
2. Diagrama simple de jobs y dependencias.
3. Explicación de los tres fallos y sus soluciones.
4. Lista de controles de seguridad aplicados.

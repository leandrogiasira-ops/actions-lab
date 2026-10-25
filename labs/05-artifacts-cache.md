# Lab 05 — Artefactos y caché

## Objetivo
Compartir archivos entre jobs y acelerar instalaciones.

## Tareas
1. Generar un reporte de pruebas en una carpeta `reports/`.
2. Subirlo con `actions/upload-artifact`.
3. Crear un job dependiente que descargue el artefacto.
4. Hacer que el job consumidor liste su contenido.
5. Activar caché de pip y explicar por qué no reemplaza al artefacto.

## Criterio
Explicar la diferencia entre conservar una salida y reutilizar una dependencia para acelerar una ejecución.

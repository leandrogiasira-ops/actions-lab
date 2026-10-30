# GitHub Actions Course — Starter Kit 

Material base para laboratorios de un track de GitHub Actions. Está pensado para clonar este contenido a repositorios propios de GitHub.

## Repositorios sugeridos

1. `meditrack-api` — aplicación de práctica, tests y workflows.
2. `github-actions-course` — instrucciones, retos y rúbricas (opcional).
3. `github-actions-reusable-workflows` — reusable workflows y composite actions (etapa avanzada).

Para comenzar rápido, puedes usar este kit como un solo repositorio y separar los proyectos más adelante.

## Requisitos locales

- Git y una cuenta GitHub.
- Python 3.11 o 3.12.
- Opcional: VS Code con extensión YAML.
- No se requiere self-hosted runner para los primeros laboratorios.

## Laboratorios

- `labs/01-first-workflow.md`
- `labs/02-events-and-filters.md`
- `labs/03-contexts-outputs.md`
- `labs/04-needs-matrix.md`
- `labs/05-artifacts-cache.md`
- `labs/06-reuse.md`
- `labs/07-environments-security.md`
- `labs/08-debugging-capstone.md`

## Seguridad

- Nunca commits secretos.
- Comienza con permisos mínimos.
- No ejecutes código no confiable de pull requests con secretos o privilegios de escritura.
- Revisa versiones y seguridad de las actions externas antes de usar en producción.
- Los ejemplos de despliegue de este kit son simulaciones.

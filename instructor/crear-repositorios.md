# Cómo organizar los repositorios en GitHub

## Opción recomendada para empezar
Crear un solo repositorio `github-actions-labs` a partir de este kit. Es más simple para una estudiante que recién comienza y evita mantener demasiados repos.

## Opción modular al avanzar
1. `meditrack-api`: aplicación, pruebas y CI.
2. `github-actions-course`: README del curso, enlaces, ejercicios y rúbricas.
3. `github-actions-reusable-workflows`: reusable workflows y composite actions, idealmente cuando ya se entiendan los conceptos.

## Configuración sugerida
- Rama por defecto: `main`.
- Proteger `main` cuando la configuración del repositorio lo permita.
- Requerir que el workflow de CI pase antes de integrar PRs.
- Activar Issues para registrar tareas y errores.
- No agregar secrets en los primeros laboratorios.
- En laboratorios de seguridad, utilizar ejemplos ficticios y credenciales temporales cuando sean imprescindibles.

## Comandos para publicar el starter kit
```bash
git init
git add .
git commit -m "chore: add GitHub Actions learning labs"
git branch -M main
git remote add origin https://github.com/<OWNER>/github-actions-labs.git
git push -u origin main
```

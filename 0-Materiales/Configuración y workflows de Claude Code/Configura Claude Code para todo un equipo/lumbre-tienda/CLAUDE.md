# Lumbre · tienda online

Repositorio único de la tienda online de Lumbre (menaje y hogar): API en `src/api`, frontend en React en `frontend/` e infraestructura en `terraform/`.

## Comandos

- Tests: `npm test`
- Lint: `npm run lint`

## Convenciones de la API (src/api)

- Toda la entrada se valida con zod antes de usarla.
- Los errores siempre con el formato `{ error: { code, message } }`, usando `apiError` de `src/api/errors.ts`.
- Los importes viajan en céntimos, como enteros. Nunca en euros con decimales.
- Las consultas SQL siempre con parámetros (`$1`, `$2`…). Nunca concatenando valores.

## Normas de testing

- Cada test vive junto al componente que prueba, con el mismo nombre y la extensión `.test.tsx`.
- Usa Testing Library y busca los elementos como lo haría una persona (por texto o por rol).
- Nada de snapshots.
- Los nombres de los tests empiezan por «debería…».

## Infraestructura (terraform)

- Cada recurso lleva la etiqueta `entorno`.
- La región siempre por variable, nunca escrita en el recurso.
- Nunca ejecutes `terraform apply` ni `terraform destroy`: solo `terraform plan`.

## Preferencias de Ana

- Ana prefiere respuestas muy cortas, con emojis, y que no le expliques el código que cambias.

## Cómo publicar una versión

1. Comprueba que estás en la rama `main` y que `git status` no tiene cambios pendientes.
2. Revisa los commits desde la última versión con `git log --oneline`.
3. Decide el número de versión siguiendo versionado semántico.
4. Actualiza el campo `version` de `package.json`.
5. Añade al principio de `CHANGELOG.md` una sección con la versión nueva y un punto por cada cambio visible para el cliente, en español.
6. No incluyas en el registro los cambios internos (refactorizaciones, tests, CI).
7. Pide a una persona del equipo que revise `package.json` y `CHANGELOG.md`.
8. Crea el commit con el mensaje `Versión X.Y.Z`.
9. Crea la etiqueta `vX.Y.Z`.
10. Sube la rama y la etiqueta.
11. El despliegue a producción lo lanza el pipeline al detectar la etiqueta.
12. Avisa en el canal del equipo con el enlace al registro de cambios.

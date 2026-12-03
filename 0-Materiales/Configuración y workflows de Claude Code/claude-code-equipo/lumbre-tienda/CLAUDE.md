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

## Cómo crear un componente nuevo del frontend

1. Crea el componente en `frontend/src/components/<Nombre>.tsx`, como función exportada con nombre (sin `export default`).
2. Tipa las props con un `type Props` al principio del archivo.
3. Los precios llegan en céntimos: muéstralos con dos decimales y el símbolo €.
4. Usa etiquetas HTML semánticas y añade `aria-label` cuando el texto visible no baste.
5. Crea su test al lado, `<Nombre>.test.tsx`, con al menos un caso que renderice el componente y busque un texto visible.
6. No instales dependencias nuevas ni toques otros componentes.
7. Al terminar, enumera los archivos creados.

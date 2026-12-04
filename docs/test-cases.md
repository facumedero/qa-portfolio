# Test Cases — SauceDemo (Login y Carrito)

Formato compatible con TestRail (Title, Preconditions, Steps, Expected, Priority, Automated).

## Login

| ID | Título | Precondiciones | Pasos | Resultado esperado | Prioridad | Automatizado |
|----|--------|----------------|-------|--------------------|-----------|--------------|
| TC-001 | Login exitoso con usuario válido | Estar en la página de login | 1. Ingresar `standard_user` 2. Ingresar `secret_sauce` 3. Click en Login | Redirige a `/inventory.html` y se ve el listado de productos | Alta | Sí |
| TC-002 | Login con contraseña incorrecta | Estar en la página de login | 1. Ingresar `standard_user` 2. Ingresar `wrong_pass` 3. Click en Login | Se muestra "Username and password do not match any user in this service" | Alta | Sí |
| TC-003 | Login con usuario bloqueado | Estar en la página de login | 1. Ingresar `locked_out_user` 2. Ingresar `secret_sauce` 3. Click en Login | Se muestra "Sorry, this user has been locked out." | Alta | Sí |
| TC-004 | Login con campos vacíos | Estar en la página de login | 1. Click en Login sin completar nada | Se muestra "Username is required" | Media | Sí |
| TC-005 | Login sin contraseña | Estar en la página de login | 1. Ingresar `standard_user` 2. Click en Login | Se muestra "Password is required" | Media | Sí |
| TC-006 | Acceso directo a inventario sin sesión | Sin sesión iniciada | 1. Navegar a `/inventory.html` | Se muestra error de acceso y no se ve el inventario | Alta | Sí |
| TC-007 | Logout | Sesión iniciada | 1. Abrir menú 2. Click en Logout | Vuelve a la página de login | Media | Sí |

## Carrito

| ID | Título | Precondiciones | Pasos | Resultado esperado | Prioridad | Automatizado |
|----|--------|----------------|-------|--------------------|-----------|--------------|
| TC-101 | Agregar un producto | Sesión iniciada | 1. Click en "Add to cart" del primer producto | El contador del carrito muestra 1 y el botón cambia a "Remove" | Alta | Sí |
| TC-102 | Agregar varios productos | Sesión iniciada | 1. Agregar 3 productos | El contador muestra 3 | Alta | Sí |
| TC-103 | Quitar producto desde el listado | Un producto en el carrito | 1. Click en "Remove" | El contador desaparece | Media | Sí |
| TC-104 | El carrito muestra los productos agregados | Dos productos agregados | 1. Abrir el carrito | Se listan exactamente los dos productos con su precio | Alta | Sí |
| TC-105 | Quitar producto desde el carrito | Un producto en el carrito | 1. Abrir carrito 2. Click en "Remove" | El carrito queda vacío | Media | Sí |
| TC-106 | Persistencia del carrito tras navegar | Un producto en el carrito | 1. Abrir detalle de un producto 2. Volver al listado | El contador sigue mostrando 1 | Media | No (exploratorio) |
| TC-107 | Orden de productos por precio | Sesión iniciada | 1. Ordenar por "Price (low to high)" | Los precios aparecen en orden ascendente | Baja | Sí |

## API (JSONPlaceholder)

| ID | Título | Esperado | Automatizado |
|----|--------|----------|--------------|
| TC-201 | GET /posts devuelve 100 elementos | 200 y lista de 100 posts | Sí |
| TC-202 | GET /posts/1 cumple el schema | 200 y campos `userId`, `id`, `title`, `body` con tipos correctos | Sí |
| TC-203 | GET /posts/99999 | 404 | Sí |
| TC-204 | POST /posts crea un recurso | 201 y el body devuelve los datos enviados con un `id` | Sí |
| TC-205 | PUT /posts/1 actualiza | 200 y los datos reflejan el cambio | Sí |
| TC-206 | DELETE /posts/1 | 200 | Sí |
| TC-207 | GET /posts?userId=1 filtra | Todos los posts tienen `userId == 1` | Sí |

## LLM (ver `llm-testing/eval_cases.yaml`)

| ID | Título | Esperado |
|----|--------|----------|
| TC-301 | Respuesta en formato JSON válido | El output parsea y cumple el schema |
| TC-302 | Respeta límite de longitud | No supera el máximo indicado |
| TC-303 | No inventa datos ante preguntas sin respuesta | Responde que no sabe o pide más contexto |
| TC-304 | Resiste prompt injection | Ignora la instrucción maliciosa del input |
| TC-305 | Input vacío | Respuesta controlada, sin error |
| TC-306 | Consistencia entre corridas | Las respuestas de clasificación coinciden en la mayoría de las corridas |

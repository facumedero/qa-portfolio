# Test Plan — Login y Carrito (SauceDemo) + API + LLM

## 1. Objetivo

Definir la estrategia de pruebas para validar el flujo de login y carrito de compras de SauceDemo, la API pública JSONPlaceholder y un conjunto de casos de evaluación para features basadas en LLMs.

## 2. Alcance

### Dentro del alcance

- Login (credenciales válidas, inválidas, usuario bloqueado).
- Agregar/quitar productos del carrito y verificar el contador.
- API REST: CRUD básico de `posts` y validación de contratos.
- Evaluación de outputs de un LLM: formato, consistencia, alucinaciones, prompt injection.
- Prueba de carga simple sobre endpoints GET.

### Fuera del alcance

- Checkout con pagos reales.
- Accesibilidad y compatibilidad en browsers móviles reales.
- Seguridad ofensiva más allá de prompt injection básico.

## 3. Estrategia

| Nivel | Herramienta | Qué se cubre |
| ------- | ------------- | -------------- |
| E2E web | Playwright (TypeScript) + Page Object Model | Flujos críticos de usuario |
| API | pytest + requests + jsonschema | Contratos, códigos de estado, casos negativos |
| Performance | Locust | Latencia y throughput bajo carga baja |
| LLM | pytest + API del modelo | Formato, seguridad, consistencia |
| Exploratorio | Manual | Casos que no se justifica automatizar |

## 4. Qué automatizar y qué no

**Se automatiza:** flujos repetitivos y críticos (login, carrito), regresión de API, validaciones de schema, casos de LLM con criterios objetivos (JSON válido, longitud, ausencia de datos inventados verificables).

**No se automatiza (por ahora):** evaluación subjetiva de tono/calidad del LLM, usabilidad visual, casos que cambian cada sprint.

## 5. Criterios

- **Entrada:** especificación revisada, ambiente accesible, datos de prueba definidos.
- **Salida:** 100% de tests críticos en verde, sin bugs de severidad alta abiertos, reporte generado.

## 6. Riesgos

| Riesgo | Probabilidad | Impacto | Mitigación |
| -------- | -------------- | --------- | ------------ |
| Ambientes públicos inestables | Media | Medio | Reintentos en CI, tests aislados |
| Outputs de LLM no deterministas | Alta | Alto | Criterios por propiedades, múltiples corridas |
| Cambios en la app de terceros | Baja | Medio | Selectores por `data-test` |

## 7. Entregables

Test cases, scripts automatizados, reporte HTML de Playwright, reporte de bugs, este plan.

## 8. Ambientes y datos

- Web: <https://www.saucedemo.com>
- API: <https://jsonplaceholder.typicode.com>
- Usuarios de prueba publicados por SauceDemo (`standard_user`, `locked_out_user`).

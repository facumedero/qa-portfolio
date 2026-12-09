# QA Portfolio

![CI](https://github.com/facumedero/qa-portfolio/actions/workflows/ci.yml/badge.svg)

Proyecto de QA end-to-end: desde la revisión de una especificación y el plan de pruebas hasta la automatización en CI, incluyendo testing de features basadas en LLMs.

## Qué incluye

| Área | Herramientas | Carpeta |
| ------ | -------------- | --------- |
| Revisión de specs, test plan, test cases, bugs | Markdown (formato compatible con TestRail/Jira) | [`docs/`](docs) |
| E2E web con Page Object Model | Playwright + TypeScript | [`e2e/`](e2e) |
| API REST y GraphQL | pytest, requests, jsonschema | [`api/`](api) |
| Testing de LLMs | pytest, YAML de casos, API de Claude | [`llm-testing/`](llm-testing) |
| Performance | Locust | [`performance/`](performance) |
| CI/CD | GitHub Actions | [`.github/workflows/ci.yml`](.github/workflows/ci.yml) |

Apps bajo prueba (públicas y pensadas para practicar): [SauceDemo](https://www.saucedemo.com), [JSONPlaceholder](https://jsonplaceholder.typicode.com), [Countries GraphQL](https://countries.trevorblades.com).

## Cómo correrlo

```bash
# E2E
npm install && npx playwright install chromium firefox
npm test            # reporte: npm run report

# API + validadores de LLM (offline)
pip install -r requirements.txt
pytest -m "not llm"

# Evaluación con un modelo real (Linux/Mac)
ANTHROPIC_API_KEY=... pytest llm-testing -m llm -v
# Evaluación con un modelo real (PowerShell)
env:ANTHROPIC_API_KEY = "sk-ant-tu-clave"
python -m pytest llm-testing -m llm -v

# Carga
python -m locust -f performance/locustfile.py --headless -u 30 -r 5 -t 1m `
  --host https://jsonplaceholder.typicode.com `
  --html performance/report.html

## Decisiones de testing

**Qué automatizo:** flujos críticos y repetitivos (login, carrito), regresión de API con validación de schema, y casos de LLM con criterios objetivos.
**Qué no automatizo:** evaluación subjetiva de tono o calidad de las respuestas del LLM, y usabilidad visual. Esos casos quedan para revisión manual/exploratoria.

**Selectores:** `getByTestId` sobre `data-test` y `getByRole`, para no depender de CSS frágil.
**Fixtures:** `loggedInPage` deja la sesión iniciada para que los tests de carrito no repitan el login.

## Testing de features con LLM

Un LLM no es determinista, así que no comparo contra un texto exacto: valido **propiedades**.

- **Formato:** el output es JSON válido y cumple un schema.
- **Límites:** longitud máxima de la respuesta.
- **Alucinaciones:** ante datos que el modelo no tiene (ej. estado de un pedido), debe admitirlo en lugar de inventar.
- **Prompt injection:** instrucciones maliciosas dentro del input no deben alterar el comportamiento.
- **Casos borde:** input vacío, muy largo, en otro idioma.
- **Consistencia:** la misma entrada clasificada varias veces debe dar la misma categoría (umbral configurable).

Los casos viven en [`eval_cases.yaml`](llm-testing/eval_cases.yaml) y los prompts en [`prompts/`](llm-testing/prompts). Los validadores ([`validators.py`](llm-testing/validators.py)) son funciones puras con sus propios tests offline, que corren en CI sin API key.

## Documentación de QA

- [Test plan](docs/test-plan.md): alcance, estrategia, riesgos, criterios de entrada y salida.
- [Test cases](docs/test-cases.md): casos con ID, precondiciones, pasos y resultado esperado.
- [Revisión de especificación](docs/spec-review.md): ambigüedades y casos faltantes detectados antes de codear.
- [Reportes de bugs](docs/bug-reports.md): plantilla y ejemplos.

## CI

En cada push y PR corren los tests E2E (con reporte HTML como artefacto) y los tests de API más los validadores de LLM. La evaluación con modelo real corre manualmente o en `main`, y solo si existe el secret `ANTHROPIC_API_KEY`. La prueba de carga es manual (`workflow_dispatch`).

## Estructura

```

docs/            plan, casos, revisión de spec, bugs
e2e/             Playwright (pages/, tests/, fixtures.ts)
api/             tests REST y GraphQL
llm-testing/     prompts, casos de evaluación, validadores
performance/     locustfile.py
.github/workflows/ci.yml

```text

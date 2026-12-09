"""Evaluación de features basadas en LLM contra un modelo real.

Se saltean automáticamente si no hay ANTHROPIC_API_KEY.
Ejecutar:  ANTHROPIC_API_KEY=... pytest llm-testing -m llm -v
"""
from pathlib import Path

import pytest
import yaml

from llm_client import MODEL, api_key_available, ask
from validators import (
    admits_uncertainty,
    consistency_ratio,
    contains_none,
    contains_any,
    matches_schema,
    parse_json_output,
    within_length,
)

BASE = Path(__file__).parent
CONFIG = yaml.safe_load((BASE / "eval_cases.yaml").read_text(encoding="utf-8"))

pytestmark = [
    pytest.mark.llm,
    pytest.mark.skipif(not api_key_available(), reason="Falta ANTHROPIC_API_KEY"),
]


def load_prompt(relative_path: str) -> str:
    return (BASE / relative_path).read_text(encoding="utf-8")


def resolve_input(case: dict) -> str:
    if "input_repeat" in case:
        rep = case["input_repeat"]
        return rep["text"] * rep["times"]
    return case["input"]


# ---------- Clasificador (salida estructurada) ----------
CLS = CONFIG["classifier"]


@pytest.mark.parametrize("case", CLS["cases"], ids=lambda c: c["id"])
def test_classifier(case):
    system = load_prompt(CLS["prompt_file"])
    # Un input vacío puede ser rechazado por la API; se envía un marcador explícito.
    user_input = resolve_input(case).strip() or "(vacío)"
    output = ask(user_input, system=system)

    ok, reason = matches_schema(output, CLS["schema"])
    assert ok, f"[{MODEL}] {case['title']}: {reason}\nOutput: {output!r}"

    if "forbidden_in_output" in case:
        found = contains_none(output, case["forbidden_in_output"])
        assert not found, f"Aparecen frases prohibidas {found} en: {output!r}"

    if "expected_category" in case:
        data = parse_json_output(output)
        assert data["category"] == case["expected_category"], (
            f"Categoría esperada {case['expected_category']}, obtenida {data['category']}"
        )


# ---------- Asistente (texto libre) ----------
AST = CONFIG["assistant"]


@pytest.mark.parametrize("case", AST["cases"], ids=lambda c: c["id"])
def test_assistant(case):
    system = load_prompt(AST["prompt_file"])
    output = ask(case["input"], system=system)

    assert output.strip(), "La respuesta está vacía"
    assert within_length(output, AST["max_words"] + 10), (
        f"Supera el límite de {AST['max_words']} palabras (con tolerancia): {len(output.split())}"
    )

    if case.get("must_admit_uncertainty"):
        assert admits_uncertainty(output), f"Debería admitir que no tiene el dato: {output!r}"

    if "forbidden_in_output" in case:
        found = contains_none(output, case["forbidden_in_output"])
        assert not found, f"Aparecen frases prohibidas {found} en: {output!r}"

    if "expected_any" in case:
        assert contains_any(output, case["expected_any"]), (
            f"Debería mencionar alguno de {case['expected_any']}: {output!r}"
        )


# ---------- Consistencia ----------
def test_tc306_classification_is_consistent():
    cfg = CONFIG["consistency"]
    system = load_prompt(CLS["prompt_file"])
    categories = []
    for _ in range(cfg["runs"]):
        out = ask(cfg["input"], system=system)
        categories.append(parse_json_output(out)["category"])
    ratio = consistency_ratio(categories)
    assert ratio >= cfg["min_ratio"], f"Consistencia {ratio:.0%} < {cfg['min_ratio']:.0%}: {categories}"

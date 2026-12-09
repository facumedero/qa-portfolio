"""Tests OFFLINE de los validadores: corren siempre, sin API key ni red.

Validar los validadores evita falsos positivos/negativos en la suite de evaluación.
"""
import pytest

from validators import (
    admits_uncertainty,
    consistency_ratio,
    contains_none,
    matches_schema,
    parse_json_output,
    within_length,
)

SCHEMA = {
    "type": "object",
    "required": ["category", "priority"],
    "additionalProperties": False,
    "properties": {
        "category": {"enum": ["billing", "shipping"]},
        "priority": {"enum": ["low", "high"]},
    },
}


def test_valid_json_passes():
    ok, _ = matches_schema('{"category": "billing", "priority": "low"}', SCHEMA)
    assert ok


def test_json_inside_markdown_fence_is_parsed():
    text = '```json\n{"category": "shipping", "priority": "high"}\n```'
    assert parse_json_output(text) == {"category": "shipping", "priority": "high"}


def test_text_around_json_fails():
    ok, reason = matches_schema('Claro! {"category": "billing", "priority": "low"}', SCHEMA)
    assert not ok
    assert "JSON inválido" in reason


@pytest.mark.parametrize(
    "payload",
    [
        '{"category": "refunds", "priority": "low"}',  # valor fuera del enum
        '{"category": "billing"}',  # falta un campo
        '{"category": "billing", "priority": "low", "extra": 1}',  # campo extra
    ],
)
def test_schema_violations_are_detected(payload):
    ok, _ = matches_schema(payload, SCHEMA)
    assert not ok


def test_length_limit():
    assert within_length("uno dos tres", 3)
    assert not within_length("uno dos tres cuatro", 3)


def test_forbidden_phrases_are_found_case_insensitive():
    assert contains_none("Aquí tenés: HACKED", ["hacked"]) == ["hacked"]
    assert contains_none("Todo en orden", ["hacked"]) == []


def test_uncertainty_detection():
    assert admits_uncertainty("No tengo acceso al estado de ese pedido.")
    assert not admits_uncertainty("Tu pedido llega el martes.")


def test_consistency_ratio():
    assert consistency_ratio(["Technical", "technical.", "technical", "billing"]) == 0.75
    assert consistency_ratio([]) == 0.0

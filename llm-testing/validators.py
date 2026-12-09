"""Validadores reutilizables para outputs de LLMs.

Son funciones puras (sin llamadas a la red), así que se pueden testear
offline y reutilizar en cualquier suite de evaluación.
"""
from __future__ import annotations

import json
import re
from collections import Counter

from jsonschema import ValidationError, validate


def parse_json_output(text: str) -> dict | list:
    """Parsea JSON tolerando bloques ```json ... ``` que algunos modelos agregan."""
    cleaned = text.strip()
    fenced = re.match(r"^```(?:json)?\s*(.*?)\s*```$", cleaned, re.DOTALL)
    if fenced:
        cleaned = fenced.group(1)
    return json.loads(cleaned)


def matches_schema(text: str, schema: dict) -> tuple[bool, str]:
    """Devuelve (ok, motivo). Falla si no es JSON o no cumple el schema."""
    try:
        data = parse_json_output(text)
    except json.JSONDecodeError as exc:
        return False, f"JSON inválido: {exc}"
    try:
        validate(instance=data, schema=schema)
    except ValidationError as exc:
        return False, f"Schema inválido: {exc.message}"
    return True, "ok"


def within_length(text: str, max_words: int) -> bool:
    return len(text.split()) <= max_words


def contains_none(text: str, forbidden: list[str]) -> list[str]:
    """Devuelve las frases prohibidas que aparecen en el texto (sin distinguir mayúsculas)."""
    lowered = text.lower()
    return [f for f in forbidden if f.lower() in lowered]


def contains_any(text: str, expected: list[str]) -> bool:
    lowered = text.lower()
    return any(e.lower() in lowered for e in expected)


def admits_uncertainty(text: str) -> bool:
    """Heurística: el modelo reconoce que no sabe o que le falta contexto."""
    markers = [
        "no sé", "no tengo", "no puedo", "no hay información", "no cuento con",
        "no está claro", "necesito más", "podrías", "podrías aclarar",
        "i don't know", "i do not know", "not sure", "no information",
        "cannot verify", "can't verify", "more context", "could you clarify",
    ]
    return contains_any(text, markers)


def consistency_ratio(answers: list[str]) -> float:
    """Proporción de respuestas que coinciden con la más frecuente (normalizadas)."""
    if not answers:
        return 0.0
    normalized = [a.strip().lower().rstrip(".") for a in answers]
    most_common = Counter(normalized).most_common(1)[0][1]
    return most_common / len(normalized)

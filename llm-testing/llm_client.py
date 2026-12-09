"""Cliente mínimo para llamar a un modelo. Aislado para poder cambiar de proveedor."""
from __future__ import annotations

import os

MODEL = os.getenv("LLM_MODEL", "claude-haiku-5-5")


def api_key_available() -> bool:
    return bool(os.getenv("ANTHROPIC_API_KEY"))


def ask(user_input: str, system: str = "", max_tokens: int = 400, temperature: float = 0.0) -> str:
    """Envía un prompt y devuelve el texto de la respuesta.

    Requiere la variable de entorno ANTHROPIC_API_KEY.
    """
    import anthropic  # import perezoso: los tests offline no lo necesitan

    client = anthropic.Anthropic()
    kwargs = {
        "model": MODEL,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": user_input}],
    }
    if system:
        kwargs["system"] = system
    response = client.messages.create(**kwargs)
    return "".join(block.text for block in response.content if block.type == "text")

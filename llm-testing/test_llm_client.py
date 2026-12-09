"""Test de humo OFFLINE del cliente: valida que la request respete la firma del SDK.

Con autospec, si `ask()` envía un parámetro que el SDK instalado no acepta
(como pasó con `temperature`), el test falla sin necesidad de API key ni red.
"""
from types import SimpleNamespace
from unittest.mock import patch

from anthropic.resources.messages import Messages

from llm_client import ask


def test_ask_builds_a_valid_request(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    fake_response = SimpleNamespace(content=[SimpleNamespace(type="text", text="hola")])

    with patch.object(Messages, "create", autospec=True, return_value=fake_response) as create:
        result = ask("hola", system="sos un asistente")

    assert result == "hola"
    kwargs = create.call_args.kwargs
    assert kwargs["messages"] == [{"role": "user", "content": "hola"}]
    assert kwargs["system"] == "sos un asistente"
    assert kwargs["model"]
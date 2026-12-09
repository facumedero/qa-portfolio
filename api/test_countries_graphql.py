"""Tests GraphQL sobre la API pública de países."""
import os

import pytest
import requests

GRAPHQL_URL = os.getenv("GRAPHQL_URL", "https://countries.trevorblades.com/graphql")


def run_query(query: str, variables: dict | None = None) -> requests.Response:
    return requests.post(
        GRAPHQL_URL,
        json={"query": query, "variables": variables or {}},
        timeout=15,
    )


def test_query_country_by_code():
    r = run_query('query { country(code: "AR") { name capital currency } }')
    assert r.status_code == 200
    data = r.json()
    assert "errors" not in data
    country = data["data"]["country"]
    assert country["name"] == "Argentina"
    assert country["capital"] == "Buenos Aires"


def test_query_with_variables():
    query = "query($code: ID!) { country(code: $code) { name } }"
    r = run_query(query, {"code": "BR"})
    assert r.status_code == 200
    assert r.json()["data"]["country"]["name"] == "Brazil"


def test_unknown_country_returns_null():
    r = run_query('query { country(code: "ZZ") { name } }')
    assert r.status_code == 200
    assert r.json()["data"]["country"] is None


def test_invalid_field_returns_graphql_error():
    r = run_query("query { country(code: \"AR\") { campoInexistente } }")
    # GraphQL puede responder 200 o 400 según el servidor, pero siempre informa el error
    body = r.json()
    assert "errors" in body
    assert body["errors"][0]["message"]


@pytest.mark.parametrize("code", ["AR", "UY", "CL"])
def test_country_names_not_empty(code):
    r = run_query("query($c: ID!) { country(code: $c) { name } }", {"c": code})
    assert r.json()["data"]["country"]["name"]

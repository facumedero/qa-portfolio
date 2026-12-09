"""Tests REST sobre JSONPlaceholder (TC-201 a TC-207)."""
import pytest
from jsonschema import validate

POST_SCHEMA = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string", "minLength": 1},
        "body": {"type": "string"},
    },
    "additionalProperties": False,
}


def test_tc201_list_posts_returns_100(session, base_url):
    r = session.get(f"{base_url}/posts", timeout=10)
    assert r.status_code == 200
    assert len(r.json()) == 100


def test_tc202_get_post_matches_schema(session, base_url):
    r = session.get(f"{base_url}/posts/1", timeout=10)
    assert r.status_code == 200
    validate(instance=r.json(), schema=POST_SCHEMA)


def test_tc203_unknown_post_returns_404(session, base_url):
    r = session.get(f"{base_url}/posts/99999", timeout=10)
    assert r.status_code == 404


def test_tc204_create_post(session, base_url):
    payload = {"title": "qa title", "body": "qa body", "userId": 1}
    r = session.post(f"{base_url}/posts", json=payload, timeout=10)
    assert r.status_code == 201
    body = r.json()
    assert body["title"] == payload["title"]
    assert body["userId"] == payload["userId"]
    assert "id" in body


def test_tc205_update_post(session, base_url):
    payload = {"id": 1, "title": "updated", "body": "updated body", "userId": 1}
    r = session.put(f"{base_url}/posts/1", json=payload, timeout=10)
    assert r.status_code == 200
    assert r.json()["title"] == "updated"


def test_tc206_delete_post(session, base_url):
    r = session.delete(f"{base_url}/posts/1", timeout=10)
    assert r.status_code == 200


def test_tc207_filter_by_user(session, base_url):
    r = session.get(f"{base_url}/posts", params={"userId": 1}, timeout=10)
    assert r.status_code == 200
    posts = r.json()
    assert posts, "el filtro no devolvió resultados"
    assert all(p["userId"] == 1 for p in posts)


@pytest.mark.parametrize("post_id", [0, -1, "abc"])
def test_invalid_ids_do_not_return_a_post(session, base_url, post_id):
    r = session.get(f"{base_url}/posts/{post_id}", timeout=10)
    assert r.status_code == 404

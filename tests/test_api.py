"""
Tests for the example API.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthz():
    """
    Health endpoint returns ok.
    """
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_read_item():
    """
    Item endpoint echoes the id and the query string.
    """
    response = client.get("/items/5", params={"q": "abc"})
    assert response.status_code == 200
    assert response.json() == {"item_id": 5, "q": "abc"}


def test_read_item_invalid_id():
    """
    Item id must be greater than zero.
    """
    assert client.get("/items/0").status_code == 422

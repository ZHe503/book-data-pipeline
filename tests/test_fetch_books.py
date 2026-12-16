import pytest
import requests
from main import fetch_books


class FakeResponse:
    def __init__(self, json_data, status_code=200):
        self._json_data = json_data
        self.status_code = status_code

    def json(self):
        return self._json_data

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} error")


def test_fetch_books_returns_docs(monkeypatch):
    def fake_get(url, params=None, timeout=None):
        return FakeResponse({"docs": [{"title": "Dune"}]})

    monkeypatch.setattr("main.requests.get", fake_get)

    result = fetch_books("dune")

    assert result == [{"title": "Dune"}]

def test_fetch_books_http_error(monkeypatch):
    def fake_get(*args, **kwargs):
        return FakeResponse({}, 500)

    monkeypatch.setattr(requests, "get", fake_get)

    with pytest.raises(requests.HTTPError):
        fetch_books("dune")

def test_fetch_books_no_results(monkeypatch):
    def fake_get(*args, **kwargs):
        return FakeResponse({"docs": []}, 200)

    monkeypatch.setattr(requests, "get", fake_get)

    result = fetch_books("dune")

    assert result == []

def test_fetch_books_correct_request(monkeypatch):
    calls = {}

    def fake_get(url, params, timeout):
        calls["url"] = url
        calls["params"] = params
        calls["timeout"] = timeout

        return FakeResponse({"docs": []}, 200)

    monkeypatch.setattr(requests, "get", fake_get)

    fetch_books("dune")

    assert calls["params"] == {"q": "dune"}
    assert calls["timeout"] == 10
    assert calls["url"] == "https://openlibrary.org/search.json"

def test_fetch_books_missing_docs(monkeypatch):
    def fake_get(*args, **kwargs):
        return FakeResponse({})

    monkeypatch.setattr("main.requests.get", fake_get)

    result = fetch_books("dune")

    assert result == []
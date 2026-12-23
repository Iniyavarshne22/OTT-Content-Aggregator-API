
from types import SimpleNamespace

from app.routes import search as search_route


def sample_title():
    return SimpleNamespace(
        id=1,
        name="Inception",
        description=None,
        release_year=2010,
        content_type="Movie",
        genres=[
            SimpleNamespace(name="Action"),
            SimpleNamespace(name="Thriller"),
        ],
        platforms=[
            SimpleNamespace(name="Netflix"),
        ],
    )


def test_search_by_title(client, monkeypatch):
    monkeypatch.setattr(
        search_route,
        "search_titles",
        lambda **kwargs: [sample_title()]
    )

    response = client.get(
        "/titles/search",
        params={"name": "Inception"}
    )

    assert response.status_code == 200
    assert response.json()[0]["name"] == "Inception"


def test_filter_by_genre(client, monkeypatch):
    monkeypatch.setattr(
        search_route,
        "search_titles",
        lambda **kwargs: [sample_title()]
    )

    response = client.get(
        "/titles/search",
        params={"genre": "Action"}
    )

    assert response.status_code == 200
    assert "Action" in response.json()[0]["genres"]


def test_filter_by_year(client, monkeypatch):
    monkeypatch.setattr(
        search_route,
        "search_titles",
        lambda **kwargs: [sample_title()]
    )

    response = client.get(
        "/titles/search",
        params={"year": 2010}
    )

    assert response.status_code == 200
    assert response.json()[0]["release_year"] == 2010


def test_filter_by_platform(client, monkeypatch):
    monkeypatch.setattr(
        search_route,
        "search_titles",
        lambda **kwargs: [sample_title()]
    )

    response = client.get(
        "/titles/search",
        params={"platform": "Netflix"}
    )

    assert response.status_code == 200
    assert "Netflix" in response.json()[0]["platforms"]


def test_combined_filters(client, monkeypatch):
    captured = {}

    def mock_search_titles(**kwargs):
        captured.update(kwargs)
        return [sample_title()]

    monkeypatch.setattr(
        search_route,
        "search_titles",
        mock_search_titles
    )

    response = client.get(
        "/titles/search",
        params={
            "name": "Inception",
            "genre": "Action",
            "year": 2010,
            "platform": "Netflix",
        }
    )

    assert response.status_code == 200
    assert captured["name"] == "Inception"
    assert captured["genre"] == "Action"
    assert captured["year"] == 2010
    assert captured["platform"] == "Netflix"


def test_search_no_results(client, monkeypatch):
    monkeypatch.setattr(
        search_route,
        "search_titles",
        lambda **kwargs: []
    )

    response = client.get(
        "/titles/search",
        params={"name": "UnknownMovie"}
    )

    assert response.status_code == 200
    assert response.json() == []


def test_search_without_filters(client, monkeypatch):
    monkeypatch.setattr(
        search_route,
        "search_titles",
        lambda **kwargs: [sample_title()]
    )

    response = client.get("/titles/search")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_search_invalid_year(client):
    response = client.get(
        "/titles/search",
        params={"year": "abc"}
    )

    assert response.status_code == 422

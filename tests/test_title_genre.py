
from types import SimpleNamespace

from app.services import title_genre_service


def test_add_genre_success(client, monkeypatch):
    genre = SimpleNamespace(id=1, name="Action")

    monkeypatch.setattr(
        title_genre_service,
        "add_genre_to_title",
        lambda *args: ("success", genre)
    )

    response = client.post("/titles/1/genres/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Genre associated with title successfully"
    assert response.json()["genre"]["name"] == "Action"


def test_add_genre_title_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "add_genre_to_title",
        lambda *args: ("title_not_found", None)
    )

    response = client.post("/titles/999/genres/1")

    assert response.status_code == 404
    assert response.json()["detail"] == "Title not found"


def test_add_genre_genre_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "add_genre_to_title",
        lambda *args: ("genre_not_found", None)
    )

    response = client.post("/titles/1/genres/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Genre not found"


def test_add_duplicate_genre(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "add_genre_to_title",
        lambda *args: ("already_associated", None)
    )

    response = client.post("/titles/1/genres/1")

    assert response.status_code == 409


def test_get_title_genres(client, monkeypatch):
    genres = [
        SimpleNamespace(id=1, name="Action"),
        SimpleNamespace(id=2, name="Comedy")
    ]

    monkeypatch.setattr(
        title_genre_service,
        "get_title_genres",
        lambda *args: genres
    )

    response = client.get("/titles/1/genres")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["name"] == "Action"


def test_get_title_genres_title_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "get_title_genres",
        lambda *args: None
    )

    response = client.get("/titles/999/genres")

    assert response.status_code == 404
    assert response.json()["detail"] == "Title not found"


def test_remove_genre_success(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "remove_genre_from_title",
        lambda *args: "success"
    )

    response = client.delete("/titles/1/genres/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Genre removed from title successfully"


def test_remove_genre_title_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "remove_genre_from_title",
        lambda *args: "title_not_found"
    )

    response = client.delete("/titles/999/genres/1")

    assert response.status_code == 404


def test_remove_genre_genre_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "remove_genre_from_title",
        lambda *args: "genre_not_found"
    )

    response = client.delete("/titles/1/genres/999")

    assert response.status_code == 404


def test_remove_genre_not_associated(client, monkeypatch):
    monkeypatch.setattr(
        title_genre_service,
        "remove_genre_from_title",
        lambda *args: "not_associated"
    )

    response = client.delete("/titles/1/genres/2")

    assert response.status_code == 404

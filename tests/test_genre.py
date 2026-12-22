
from app.services import genre_service


def test_create_genre(client, monkeypatch):
    sample = {"id": 1, "name": "Action"}

    monkeypatch.setattr(
        genre_service,
        "create_genre",
        lambda *args: sample
    )

    response = client.post(
        "/genres/",
        json={"name": "Action"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Action"


def test_get_all_genres(client, monkeypatch):
    sample = [{"id": 1, "name": "Action"}]

    monkeypatch.setattr(
        genre_service,
        "get_genres",
        lambda *args: sample
    )

    response = client.get("/genres/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_genre_by_id(client, monkeypatch):
    sample = {"id": 1, "name": "Action"}

    monkeypatch.setattr(
        genre_service,
        "get_genre",
        lambda *args: sample
    )

    response = client.get("/genres/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_genre_not_found(client, monkeypatch):
    monkeypatch.setattr(
        genre_service,
        "get_genre",
        lambda *args: None
    )

    response = client.get("/genres/999")

    assert response.status_code == 404


def test_update_genre(client, monkeypatch):
    sample = {"id": 1, "name": "Comedy"}

    monkeypatch.setattr(
        genre_service,
        "update_genre",
        lambda *args: sample
    )

    response = client.put(
        "/genres/1",
        json={"name": "Comedy"}
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Comedy"


def test_delete_genre(client, monkeypatch):
    monkeypatch.setattr(
        genre_service,
        "delete_genre",
        lambda *args: True
    )

    response = client.delete("/genres/1")

    assert response.status_code == 200


def test_delete_genre_not_found(client, monkeypatch):
    monkeypatch.setattr(
        genre_service,
        "delete_genre",
        lambda *args: None
    )

    response = client.delete("/genres/999")

    assert response.status_code == 404


def test_create_genre_invalid_data(client):
    response = client.post("/genres/", json={})

    assert response.status_code == 422

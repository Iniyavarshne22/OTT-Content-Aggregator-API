
from app.services import platform_service


def test_create_platform(client, monkeypatch):
    sample = {"id": 1, "name": "Netflix", "website": "https://netflix.com"}
    monkeypatch.setattr(platform_service, "create_platform", lambda *args: sample)

    response = client.post(
        "/platforms/",
        json={"name": "Netflix", "website": "https://netflix.com"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Netflix"


def test_get_all_platforms(client, monkeypatch):
    sample = [{"id": 1, "name": "Netflix", "website": "https://netflix.com"}]
    monkeypatch.setattr(platform_service, "get_platforms", lambda *args: sample)

    response = client.get("/platforms/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_platform_by_id(client, monkeypatch):
    sample = {"id": 1, "name": "Netflix", "website": "https://netflix.com"}
    monkeypatch.setattr(platform_service, "get_platform", lambda *args: sample)

    response = client.get("/platforms/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_platform_not_found(client, monkeypatch):
    monkeypatch.setattr(platform_service, "get_platform", lambda *args: None)

    response = client.get("/platforms/999")

    assert response.status_code == 404


def test_update_platform(client, monkeypatch):
    sample = {"id": 1, "name": "Prime Video", "website": "https://primevideo.com"}
    monkeypatch.setattr(platform_service, "update_platform", lambda *args: sample)

    response = client.put(
        "/platforms/1",
        json={"name": "Prime Video", "website": "https://primevideo.com"}
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Prime Video"


def test_delete_platform(client, monkeypatch):
    monkeypatch.setattr(platform_service, "delete_platform", lambda *args: True)

    response = client.delete("/platforms/1")

    assert response.status_code == 200


def test_delete_platform_not_found(client, monkeypatch):
    monkeypatch.setattr(platform_service, "delete_platform", lambda *args: None)

    response = client.delete("/platforms/999")

    assert response.status_code == 404


def test_create_platform_invalid_data(client):
    response = client.post("/platforms/", json={})

    assert response.status_code == 422

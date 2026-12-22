
from types import SimpleNamespace

from app.services import title_platform_service


def test_add_platform_success(client, monkeypatch):
    platform = SimpleNamespace(
        id=1, name="Netflix", website="https://netflix.com"
    )

    monkeypatch.setattr(
        title_platform_service,
        "add_platform_to_title",
        lambda *args: ("success", platform)
    )

    response = client.post("/titles/1/platforms/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Platform associated with title successfully"
    assert response.json()["platform"]["name"] == "Netflix"


def test_add_platform_title_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "add_platform_to_title",
        lambda *args: ("title_not_found", None)
    )

    response = client.post("/titles/999/platforms/1")

    assert response.status_code == 404
    assert response.json()["detail"] == "Title not found"


def test_add_platform_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "add_platform_to_title",
        lambda *args: ("platform_not_found", None)
    )

    response = client.post("/titles/1/platforms/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Platform not found"


def test_add_duplicate_platform(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "add_platform_to_title",
        lambda *args: ("already_associated", None)
    )

    response = client.post("/titles/1/platforms/1")

    assert response.status_code == 409


def test_get_title_platforms(client, monkeypatch):
    platforms = [
        SimpleNamespace(id=1, name="Netflix", website="https://netflix.com"),
        SimpleNamespace(id=2, name="Prime Video", website="https://primevideo.com")
    ]

    monkeypatch.setattr(
        title_platform_service,
        "get_title_platforms",
        lambda *args: platforms
    )

    response = client.get("/titles/1/platforms")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["name"] == "Netflix"


def test_get_title_platforms_title_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "get_title_platforms",
        lambda *args: None
    )

    response = client.get("/titles/999/platforms")

    assert response.status_code == 404
    assert response.json()["detail"] == "Title not found"


def test_remove_platform_success(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "remove_platform_from_title",
        lambda *args: "success"
    )

    response = client.delete("/titles/1/platforms/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Platform removed from title successfully"


def test_remove_platform_title_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "remove_platform_from_title",
        lambda *args: "title_not_found"
    )

    response = client.delete("/titles/999/platforms/1")

    assert response.status_code == 404


def test_remove_platform_not_found(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "remove_platform_from_title",
        lambda *args: "platform_not_found"
    )

    response = client.delete("/titles/1/platforms/999")

    assert response.status_code == 404


def test_remove_platform_not_associated(client, monkeypatch):
    monkeypatch.setattr(
        title_platform_service,
        "remove_platform_from_title",
        lambda *args: "not_associated"
    )

    response = client.delete("/titles/1/platforms/2")

    assert response.status_code == 404

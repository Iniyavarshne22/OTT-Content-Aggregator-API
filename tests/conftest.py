import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    original_startup = app.router.on_startup.copy()
    app.router.on_startup.clear()

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.router.on_startup[:] = original_startup

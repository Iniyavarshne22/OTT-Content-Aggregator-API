
from contextlib import asynccontextmanager

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    @asynccontextmanager
    async def test_lifespan(app):
        yield

    original_lifespan = app.router.lifespan_context
    app.router.lifespan_context = test_lifespan

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.router.lifespan_context = original_lifespan

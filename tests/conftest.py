import pytest
from fastapi.testclient import TestClient

from src.api.main import app


@pytest.fixture
def client():
    """Test client fixture for FastAPI app."""
    return TestClient(app)


@pytest.fixture
def async_client():
    """Async test client fixture for FastAPI app."""
    import httpx
    return httpx.AsyncClient(app=app, base_url="http://test")

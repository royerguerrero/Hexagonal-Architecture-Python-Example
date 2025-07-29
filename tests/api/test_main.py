import pytest
from fastapi.testclient import TestClient

from src.api.main import app


class TestMainAPI:
    """Integration tests for main API endpoints."""
    
    def test_root_endpoint_redirect(self, client: TestClient):
        """Test the root endpoint redirects to docs."""
        response = client.get("/", follow_redirects=False)
        assert response.status_code == 307  # Temporary redirect
        assert response.headers["location"] == "/docs"
    
    def test_docs_endpoint(self, client: TestClient):
        """Test the docs endpoint is accessible."""
        response = client.get("/docs")
        assert response.status_code == 200 
import pytest
from fastapi.testclient import TestClient


class TestSimulatorAPI:
    """Integration tests for simulator API endpoints."""

    @pytest.fixture
    def auth_headers(self):
        """Authentication headers for API requests."""
        return {"Authorization": "Bearer TOP_SECRET"}

    def test_simulate_payment_plan_success(self, client: TestClient, auth_headers):
        """Test successful simulation through the API endpoint."""
        # Arrange - Same data as domain test
        request_data = {
            "amount": 2_000_000,
            "term": 9,
            "rates": [
                {
                    "from_day": 1,
                    "to_day": 30,
                    "value": 0.2639,
                },
                {
                    "from_day": 31,
                    "to_day": 60,
                    "value": 0.2450,
                },
                {
                    "from_day": 61,
                    "to_day": 90,
                    "value": 0.2200
                },
            ],
            "payments": [
                {"day": 15, "amount": 200_000},
                {"day": 30, "amount": 150_000},
                {"day": 45, "amount": 300_000},
                {"day": 60, "amount": 250_000},
                {"day": 75, "amount": 180_000}
            ]
        }

        # Act
        response = client.post(
            "/simulator/payment_plan",
            json=request_data,
            headers=auth_headers
        )

        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert "data" in response_data
        # The response contains simulation data, not the original request data
        # Check that we have simulation results
        assert isinstance(response_data["data"], dict)

    def test_simulate_payment_plan_invalid_amount(self, client: TestClient, auth_headers):
        """Test simulation with invalid amount."""
        request_data = {
            "amount": -1000,  # Invalid negative amount
            "term": 9,
            "rates": [],
            "payments": []
        }

        response = client.post(
            "/simulator/payment_plan",
            json=request_data,
            headers=auth_headers
        )
        assert response.status_code == 422  # Validation error

    def test_simulate_payment_plan_invalid_term(self, client: TestClient, auth_headers):
        """Test simulation with invalid term."""
        request_data = {
            "amount": 2_000_000,
            "term": 0,  # Invalid term
            "rates": [],
            "payments": []
        }

        response = client.post("/simulator/payment_plan",
                               json=request_data, headers=auth_headers)
        assert response.status_code == 422  # Validation error

    def test_simulate_payment_plan_invalid_rate_period(self, client: TestClient, auth_headers):
        """Test simulation with invalid rate period."""
        request_data = {
            "amount": 2_000_000,
            "term": 9,
            "rates": [
                {
                    "from_day": 30,
                    "to_day": 1,  # Invalid: from_day > to_day
                    "value": 0.2639,
                }
            ],
            "payments": []
        }

        response = client.post("/simulator/payment_plan",
                               json=request_data, headers=auth_headers)
        # Internal server error due to domain validation
        assert response.status_code == 500

    def test_simulate_payment_plan_invalid_payment(self, client: TestClient, auth_headers):
        """Test simulation with invalid payment."""
        request_data = {
            "amount": 2_000_000,
            "term": 9,
            "rates": [],
            "payments": [
                {"day": 0, "amount": 200_000}  # Invalid day
            ]
        }

        response = client.post("/simulator/payment_plan",
                               json=request_data, headers=auth_headers)
        assert response.status_code == 422  # Validation error

    def test_simulate_payment_plan_empty_request(self, client: TestClient, auth_headers):
        """Test simulation with empty request."""
        request_data = {}

        response = client.post("/simulator/payment_plan",
                               json=request_data, headers=auth_headers)
        assert response.status_code == 422  # Validation error

    def test_simulate_payment_plan_missing_required_fields(self, client: TestClient, auth_headers):
        """Test simulation with missing required fields."""
        request_data = {
            "amount": 2_000_000
            # Missing term field
        }

        response = client.post("/simulator/payment_plan",
                               json=request_data, headers=auth_headers)
        assert response.status_code == 422  # Validation error

    def test_simulate_payment_plan_unauthorized(self, client: TestClient):
        """Test simulation without authentication."""
        request_data = {
            "amount": 2_000_000,
            "term": 9,
            "rates": [],
            "payments": []
        }

        response = client.post("/simulator/payment_plan", json=request_data)
        assert response.status_code == 403  # Forbidden - no auth

    def test_simulate_payment_plan_invalid_token(self, client: TestClient):
        """Test simulation with invalid authentication token."""
        request_data = {
            "amount": 2_000_000,
            "term": 9,
            "rates": [],
            "payments": []
        }

        headers = {"Authorization": "Bearer INVALID_TOKEN"}
        response = client.post("/simulator/payment_plan",
                               json=request_data, headers=headers)
        assert response.status_code == 400  # Bad request - invalid token

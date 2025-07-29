from unittest.mock import Mock, patch

import pytest

from src.contexts.rates.application.RateLister import RateLister
from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.Rate import Rate
from src.contexts.rates.domain.RateId import RateId


class TestRateLister:
    """Integration tests for RateLister application service."""
    
    @pytest.fixture
    def mock_repository(self):
        """Create a mock rate repository."""
        return Mock()
    
    @pytest.fixture
    def rate_lister(self, mock_repository):
        """Create RateLister with mock repository."""
        return RateLister(mock_repository)
    
    def test_list_all_rates(self, rate_lister, mock_repository):
        """Test listing all rates."""
        # Arrange
        expected_rates = [
            Rate(RateId("1"), Month(2024, 1), 100.0),
            Rate(RateId("2"), Month(2024, 2), 150.0)
        ]
        mock_repository.find_all.return_value = expected_rates
        
        # Act
        result = rate_lister.list_all()
        
        # Assert
        assert result == expected_rates
        mock_repository.find_all.assert_called_once()
    
    def test_list_rates_by_month(self, rate_lister, mock_repository):
        """Test listing rates by specific month."""
        # Arrange
        target_month = Month(2024, 1)
        expected_rates = [
            Rate(RateId("1"), target_month, 100.0)
        ]
        mock_repository.find_by_month.return_value = expected_rates
        
        # Act
        result = rate_lister.list_by_month(target_month)
        
        # Assert
        assert result == expected_rates
        mock_repository.find_by_month.assert_called_once_with(target_month)
    
    def test_list_rates_empty_repository(self, rate_lister, mock_repository):
        """Test listing rates when repository is empty."""
        # Arrange
        mock_repository.find_all.return_value = []
        
        # Act
        result = rate_lister.list_all()
        
        # Assert
        assert result == []
        mock_repository.find_all.assert_called_once()
    
    def test_list_rates_repository_error(self, rate_lister, mock_repository):
        """Test handling repository errors."""
        # Arrange
        mock_repository.find_all.side_effect = Exception("Database error")
        
        # Act & Assert
        with pytest.raises(Exception, match="Database error"):
            rate_lister.list_all() 
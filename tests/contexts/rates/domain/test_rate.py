import pytest

from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.Rate import Rate
from src.contexts.rates.domain.RateId import RateId


class TestRate:
    """Unit tests for Rate domain model."""
    
    def test_rate_creation(self):
        """Test creating a new Rate instance."""
        rate_id = RateId("test-id")
        month = Month(2024, 1)
        rate = Rate(rate_id, month, 100.0)
        
        assert rate.id == rate_id
        assert rate.month == month
        assert rate.amount == 100.0
    
    def test_rate_equality(self):
        """Test rate equality comparison."""
        rate1 = Rate(RateId("id1"), Month(2024, 1), 100.0)
        rate2 = Rate(RateId("id1"), Month(2024, 1), 100.0)
        rate3 = Rate(RateId("id2"), Month(2024, 1), 100.0)
        
        assert rate1 == rate2
        assert rate1 != rate3
    
    def test_rate_validation(self):
        """Test rate validation rules."""
        rate_id = RateId("test-id")
        month = Month(2024, 1)
        
        # Test negative amount
        with pytest.raises(ValueError):
            Rate(rate_id, month, -100.0)
        
        # Test zero amount
        with pytest.raises(ValueError):
            Rate(rate_id, month, 0.0)
    
    def test_rate_string_representation(self):
        """Test rate string representation."""
        rate_id = RateId("test-id")
        month = Month(2024, 1)
        rate = Rate(rate_id, month, 100.0)
        
        expected_str = f"Rate(id={rate_id}, month={month}, amount=100.0)"
        assert str(rate) == expected_str 
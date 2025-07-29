import pytest

from src.contexts.rates.domain.Month import Month


class TestMonth:
    """Unit tests for Month domain model."""
    
    def test_month_creation(self):
        """Test creating a new Month instance."""
        month = Month(2024, 1)
        assert month.year == 2024
        assert month.month == 1
    
    def test_month_equality(self):
        """Test month equality comparison."""
        month1 = Month(2024, 1)
        month2 = Month(2024, 1)
        month3 = Month(2024, 2)
        
        assert month1 == month2
        assert month1 != month3
    
    def test_month_validation(self):
        """Test month validation rules."""
        # Test invalid month (0)
        with pytest.raises(ValueError):
            Month(2024, 0)
        
        # Test invalid month (13)
        with pytest.raises(ValueError):
            Month(2024, 13)
        
        # Test negative year
        with pytest.raises(ValueError):
            Month(-1, 1)
    
    def test_month_string_representation(self):
        """Test month string representation."""
        month = Month(2024, 1)
        assert str(month) == "2024-01"
    
    def test_month_from_string(self):
        """Test creating month from string."""
        month = Month.from_string("2024-01")
        assert month.year == 2024
        assert month.month == 1
    
    def test_month_to_string(self):
        """Test converting month to string."""
        month = Month(2024, 12)
        assert month.to_string() == "2024-12" 
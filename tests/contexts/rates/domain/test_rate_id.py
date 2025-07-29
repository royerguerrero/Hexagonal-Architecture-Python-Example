import pytest

from src.contexts.rates.domain.RateId import RateId


class TestRateId:
    """Unit tests for RateId domain model."""
    
    def test_rate_id_creation(self):
        """Test creating a new RateId instance."""
        rate_id = RateId("test-id")
        assert rate_id.value == "test-id"
    
    def test_rate_id_equality(self):
        """Test rate ID equality comparison."""
        rate_id1 = RateId("id1")
        rate_id2 = RateId("id1")
        rate_id3 = RateId("id2")
        
        assert rate_id1 == rate_id2
        assert rate_id1 != rate_id3
    
    def test_rate_id_validation(self):
        """Test rate ID validation rules."""
        # Test empty string
        with pytest.raises(ValueError):
            RateId("")
        
        # Test None
        with pytest.raises(ValueError):
            RateId(None)
    
    def test_rate_id_string_representation(self):
        """Test rate ID string representation."""
        rate_id = RateId("test-id")
        assert str(rate_id) == "test-id" 
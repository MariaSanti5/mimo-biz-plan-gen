"""Tests for Business Plan Engine."""
import pytest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from utils.helpers import format_currency, calculate_roi, validate_plan_data, format_percentage
from core.engine import BizPlanEngine

class TestHelpers:
    def test_format_currency(self):
        assert format_currency(1234.5) == "$1,234.50"
    def test_calculate_roi(self):
        assert calculate_roi(100, 150) == 50.0
    def test_calculate_roi_zero(self):
        assert calculate_roi(0, 100) == 0.0
    def test_validate_plan_data_valid(self):
        ok, err = validate_plan_data({"idea": "App", "target": "Users", "budget": "50000"})
        assert ok is True
    def test_validate_plan_data_no_idea(self):
        ok, err = validate_plan_data({"target": "Users"})
        assert ok is False
    def test_format_percentage(self):
        assert format_percentage(12.5) == "12.5%"

class TestEngine:
    def test_engine_init(self):
        e = BizPlanEngine(api_key="test")
        assert e.api_key == "test"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

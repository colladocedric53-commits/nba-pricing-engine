import pytest
from nba_engine.pricing.expected_value import calculate_ev, price_ev

def test_ev_formula():
    assert calculate_ev(0.5, 2.1) == pytest.approx(0.05)

def test_price_ev_uses_lowest_method():
    result = price_ev(1.91, 1.91, "A", 2.1)
    assert result["ev_price"] == min(x["ev"] for x in result["methods"].values())

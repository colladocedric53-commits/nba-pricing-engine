import pytest
from nba_engine.pricing.devig import multiplicative, additive, power

@pytest.mark.parametrize("method", [multiplicative, additive, power])
def test_even_odds_return_half_probabilities(method):
    a, b = method(1.91, 1.91)
    assert a == pytest.approx(0.5, abs=1e-5)
    assert b == pytest.approx(0.5, abs=1e-5)

def test_invalid_odds_rejected():
    with pytest.raises(ValueError):
        multiplicative(1.0, 2.0)

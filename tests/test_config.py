import pytest
from nba_engine.config import validate_config

BASE = {
    "package_version": "0.1.0", "lane": "PRICE",
    "offer_max_age_seconds": 120, "offer_reference_gap_seconds": 120,
    "min_price_ev": 0.01, "verification_ceiling": 0.08,
    "game_exposure_cap": 0.005, "total_exposure_cap": 0.04,
    "correlated_group_cap": 0.005, "kelly_fraction": 0.25,
    "minimum_reference_books": 2,
    "devig_methods": ["multiplicative", "additive", "power"],
    "automatic_bet_execution": False,
}

def test_valid_config():
    validate_config(BASE)

def test_rejects_model_lane():
    with pytest.raises(ValueError):
        validate_config(dict(BASE, lane="MODEL"))

def test_rejects_automatic_execution():
    with pytest.raises(ValueError):
        validate_config(dict(BASE, automatic_bet_execution=True))

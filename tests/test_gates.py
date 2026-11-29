from datetime import datetime, timezone
from nba_engine.gates import validate_price_inputs

CONFIG = {
    "minimum_reference_books": 2,
    "offer_max_age_seconds": 120,
    "offer_reference_gap_seconds": 120,
}

def test_missing_fields_fail_closed():
    assert validate_price_inputs({}, CONFIG)

def test_offering_book_must_be_excluded():
    now = datetime.now(timezone.utc).isoformat()
    data = {
        "game_id": "g1", "home_team": "Home", "away_team": "Away",
        "venue": "Arena", "tip_time": now, "offered_bookmaker": "Book A",
        "market": "h2h", "selection": "Home", "line": 0,
        "offered_decimal_odds": 2.0, "offer_timestamp": now,
        "reference_books": ["Book A", "Book B"], "bankroll": 1000,
        "open_stakes": 0, "correlated_stakes": 0,
        "source_timestamp": now, "package_test_passed": True,
    }
    errors = validate_price_inputs(data, CONFIG)
    assert any("excluded" in error for error in errors)

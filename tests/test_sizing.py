from nba_engine.pricing.sizing import stake_limit

def test_game_cap_limits_stake():
    result = stake_limit(1000, 2.0, 0.20)
    assert result["stake"] <= 5.0

def test_total_exposure_room():
    result = stake_limit(1000, 2.0, 0.20, open_stakes=39)
    assert result["stake"] <= 1.0

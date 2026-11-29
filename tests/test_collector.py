from nba_engine.storage.database import save_snapshot, latest_snapshots

def test_snapshot_round_trip(tmp_path):
    db = tmp_path / "test.db"
    snapshot_id = save_snapshot([{"id": "game-1"}], {"requests_remaining": "10"}, db)
    rows = latest_snapshots(path=db)
    assert rows[0]["id"] == snapshot_id
    assert rows[0]["payload"][0]["id"] == "game-1"

"""Mobile-friendly dashboard for the NBA PRICE engine."""

import streamlit as st

from nba_engine.config import load_config, config_hash
from nba_engine.pricing.expected_value import price_ev
from nba_engine.pricing.sizing import stake_limit
from nba_engine.reporting.output import decision
from nba_engine.storage.database import latest_snapshots

st.set_page_config(page_title="NBA Pricing Engine", page_icon="🏀", layout="centered")
st.title("NBA Pricing Engine")
st.caption("PRICE mode only. Analysis tool. No bet execution.")

try:
    config = load_config()
    st.success(f"PRICE mode active · config {config_hash(config)[:12]}")
except Exception as exc:
    st.error(f"Configuration error: {exc}")
    st.stop()

tab_price, tab_data = st.tabs(["Price a market", "Collected data"])

with tab_price:
    st.subheader("Offered price")
    game_id = st.text_input("Game ID")
    home = st.text_input("Home team")
    away = st.text_input("Away team")
    venue = st.text_input("Venue")
    tip_time = st.text_input("Tip time with timezone")
    offered_book = st.text_input("Offering bookmaker")
    market = st.selectbox("Market", ["h2h", "spreads"])
    selection = st.text_input("Selection")
    line = st.text_input("Exact line (use 0 for moneyline)")
    offered_odds = st.number_input("Offered decimal odds", min_value=1.001, value=2.0, step=0.01)
    ref_a = st.number_input("Reference odds, side A", min_value=1.001, value=1.90, step=0.01)
    ref_b = st.number_input("Reference odds, side B", min_value=1.001, value=1.90, step=0.01)
    side = st.selectbox("Your selection is", ["A", "B"])
    bankroll = st.number_input("Bankroll", min_value=1.0, value=1000.0, step=100.0)
    open_stakes = st.number_input("Existing open stakes", min_value=0.0, value=0.0)
    game_stakes = st.number_input("Existing stakes on this game", min_value=0.0, value=0.0)
    correlated_stakes = st.number_input("Existing correlated stakes", min_value=0.0, value=0.0)
    st.info("This starter screen does not yet verify bookmaker timestamps, exact line matching, two-sided reference books, or package test records. It will not issue a valid PRICE PLAY.")

    if st.button("Calculate indicative EV", use_container_width=True):
        result = price_ev(ref_a, ref_b, side, offered_odds)
        sizing = stake_limit(bankroll, offered_odds, result["ev_price"], open_stakes, game_stakes, correlated_stakes)
        st.metric("Conservative EV", f"{result['ev_price']:.2%}")
        st.json(result["methods"])
        st.metric("Indicative quarter-Kelly stake cap", f"{sizing['stake']:.2f}")
        st.warning("Indicative calculation only. Full contract gates are not yet connected. Final decision: INCOMPLETE.")

with tab_data:
    st.subheader("Recent odds snapshots")
    try:
        snapshots = latest_snapshots()
        if snapshots:
            for snapshot in snapshots:
                st.write(f"Snapshot #{snapshot['id']} · {snapshot['collected_at']} · {len(snapshot['payload'])} events")
                st.json(snapshot["quota"])
        else:
            st.info("No odds snapshots collected yet.")
    except Exception as exc:
        st.error(f"Could not read snapshots: {exc}")

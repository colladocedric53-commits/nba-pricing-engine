"""Stake sizing with contract exposure limits."""

from __future__ import annotations


def stake_limit(
    bankroll: float,
    offered_decimal_odds: float,
    conservative_ev: float,
    open_stakes: float = 0.0,
    game_stakes: float = 0.0,
    correlated_stakes: float = 0.0,
    has_price_correlated_position: bool = False,
) -> dict:
    values = [bankroll, offered_decimal_odds, open_stakes, game_stakes, correlated_stakes]
    if any(value < 0 for value in values):
        raise ValueError("Bankroll and stakes must not be negative")
    if bankroll <= 0 or offered_decimal_odds <= 1:
        raise ValueError("Bankroll must be positive and decimal odds above 1")

    full_kelly = max(0.0, conservative_ev / (offered_decimal_odds - 1))
    quarter_kelly = bankroll * full_kelly * 0.25
    game_cap = bankroll * 0.005
    total_room = max(0.0, bankroll * 0.04 - open_stakes)
    correlated_cap = bankroll * 0.005 if has_price_correlated_position else float("inf")
    correlated_room = max(0.0, correlated_cap - correlated_stakes)
    stake = max(0.0, min(quarter_kelly, game_cap - game_stakes, total_room, correlated_room))
    return {
        "full_kelly_fraction": full_kelly,
        "quarter_kelly_amount": quarter_kelly,
        "stake": stake,
        "game_cap": game_cap,
        "total_exposure_room": total_room,
        "correlated_exposure_room": correlated_room,
    }

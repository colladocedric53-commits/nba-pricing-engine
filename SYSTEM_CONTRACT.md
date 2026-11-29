# NBA Pricing Engine Operator Contract

## Active lane
Only PRICE mode is enabled. MODEL mode is disabled. Automated bet execution is prohibited.

## Required inputs
A run requires game ID, teams, venue, local tip time and timezone, run time, pregame status, market, selection, exact line, offered decimal price, offering bookmaker, reference sources and timestamps, bankroll, open stakes and correlated exposure.

The offered price and reference prices must pass configured freshness and timestamp-gap limits. Exclude the offering bookmaker from references. Require at least two independent reference bookmakers with both sides of the same market and exact line.

Any missing or invalid required input produces INCOMPLETE.

## Probability and EV
Calculate no-vig probabilities using multiplicative, additive and power methods. For each method:

EV = no-vig probability × offered decimal odds - 1

EV_PRICE is the minimum EV across all three methods.

PRICE PLAY requires EV_PRICE strictly above the configured minimum and at or below the verification ceiling. EV above the ceiling is PASS pending manual verification. A failed gate is INCOMPLETE.

## Stake limits
Use quarter Kelly. Full Kelly fraction is EV_PRICE / (decimal odds - 1). Cap new exposure at 0.5% of bankroll per game, 4% total open plus new exposure, and 0.5% for correlated groups when a PRICE position exists in that group.

Allow at most one new position per game per run.

## Audit
Record package version, configuration content and hash, test result for the exact package version, sources, timestamps, inputs, calculation results and final decision. Preserve historical snapshots.

## Scope
Pregame NBA only. Do not invent closing prices, results, projections or missing market data. This software is an analytical aid, not a guarantee of profit.

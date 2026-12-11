# Data dictionary

All timestamps are UTC. The final frozen export is expected to contain:

| File | Field | Meaning |
|---|---|---|
| `spot.csv` | `spot_price` | Hourly ETH/USD spot proxy derived from Uniswap V3 pool data |
| `perp.csv` | `perp_open` | ETH perpetual four-hour candle opening price |
| `funding.csv` | `funding_rate` | Hourly Hyperliquid ETH funding rate (decimal, not percent) |
| `aave.csv` | `supply_apy` | Aave V3 Ethereum USDC supply APY in percent |

The notebook may create additional intermediate tables (execution timeline, funding ledger, signal features, position series, and PnL series). Their definitions and transformations are documented in the notebook and whitepaper.

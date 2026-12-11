# Methodology

## Objective

Evaluate whether funding and basis filters, plus volatility-aware sizing, change the return/risk profile of a matched ETH cash-and-carry position: long spot ETH and short ETH perpetual. Positive funding generally transfers payments from perpetual longs to shorts.

## Signals and variants

Let `S_t` be spot, `P_t` perpetual, and `f_t` the funding rate. Define normalized basis as `b_t = P_t / S_t - 1`. The funding signal is the mean of the four latest funding observations.

- **Passive:** continuous 1 ETH spot long / 1 ETH perpetual short, without intermediate rebalancing.
- **V1:** enter when the four-observation mean funding signal is positive; exit after two consecutive negative funding decisions.
- **V2:** V1 with `b_t > 0` required for entry.
- **V3:** V2 position scaled by `m_t = min(1, sigma_target / sigma_(t-1))`; volatility is a lagged 30-observation rolling standard deviation of normalized basis changes, and `sigma_target` is the training-sample median.

## PnL and costs

Paired price PnL is the sum of the spot-leg and perpetual-leg price changes, with opposite position signs. Funding PnL is accumulated from eligible funding observations. Transaction costs are modeled in basis points on traded notional at entry, position changes, and closing fills:

`Fees_t = (fee_bps / 10,000) * Turnover_t`

`Net PnL = Funding PnL + Price PnL - total fees`

The reconciled report uses 1 bp per fill as its primary assumption and tests 0, 2, and 5 bp.

## Evaluation

The report uses reference capital of $1,993.85. OOS return is total net PnL divided by reference capital. Annualized return is simple elapsed-time annualization, not CAGR. Sharpe is annualized from four-hour reference-capital PnL returns using `sqrt(365*6)`. Maximum drawdown is computed from cumulative PnL with initial equity at zero and normalized by reference capital.

## Benchmarks

The passive matched hedge is the principal strategy baseline. An Aave V3 Ethereum USDC supply APY reference was explored separately, but its exact daily input series is not in the bundled frozen data. It is therefore not included in the reconciled results table. If restored, it must be described as a simplified fixed-principal accrual reference, not a like-for-like risk comparison; it omits protocol, credit, liquidity, withdrawal, and principal risks.

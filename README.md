# Adaptive Funding-Aware ETH Basis Trading

Research repository for an ETH spot–perpetual cash-and-carry strategy.

## Authors

- Абдулхалимов Джамал
- Идрисов Саид Мохамед

## Project Overview

The study compares a passive matched hedge with three adaptive variants that use funding, basis, and volatility information.

This is a historical backtest, not a live trading system or a claim of risk-free arbitrage.

## Repository contents

- `whitepaper/`: five-page Russian research whitepaper (PDF and editable DOCX).
- `notebooks/`: research notebook. The main workflow before the long hash separator is the authoritative saved analysis; the later appended cells are excluded from the reported results.
- `figures/`: seven diagnostic figures.
- `results/`: reconciled out-of-sample performance and fee-sensitivity tables.
- `data/`: frozen spot, perpetual, funding, and aligned-price CSVs, original supplied archive, and SHA-256 checksums.
- `scripts/`: data export and validation helpers.
- `documentation/`: methodology, data dictionary, and reproducibility notes.
- `LLM_TRANSCRIPT.md`: index of 19 shared ChatGPT conversation links.

## Main out-of-sample results

The table below uses the saved **fixed-quantity accounting** output in the main notebook workflow, at a modeled transaction fee of 1 bp per fill and reference capital of $1,993.85. OOS duration is approximately 246.67 days. Figures are rounded to four decimals.

| Strategy | Net PnL @ 1 bp | OOS return | Annualized simple return | Annualized Sharpe | Max DD ($) | Max DD (% of capital) | Turnover |
|---|---:|---:|---:|---:|---:|---:|---:|
| Passive | $92.5882 | 4.6437% | 6.8713% | 2.5989 | -$13.9435 | -0.6993% | $7,255.18 |
| V1 | $70.8828 | 3.5551% | 5.2605% | 2.0641 | -$15.3271 | -0.7687% | $334,008.00 |
| V2 | $87.8133 | 4.4042% | 6.5169% | 2.6361 | -$15.3271 | -0.7687% | $251,067.44 |
| V3 | $84.3685 | 4.2314% | 6.2612% | 2.5568 | -$14.7622 | -0.7404% | $257,088.96 |

Passive has the highest net PnL and much lower turnover. V2 has the highest Sharpe among the four strategies. V3 modestly improves maximum drawdown versus V2 (from 0.7687% to 0.7404% of reference capital), but does not produce the highest return. These results do not establish that any strategy is executable at the modeled costs.

### Fee sensitivity

| Strategy | 0 bp | 1 bp | 2 bp | 5 bp |
|---|---:|---:|---:|---:|
| Passive | $93.3137 | $92.5882 | $91.8626 | $89.6861 |
| V1 | $104.2836 | $70.8828 | $37.4820 | -$62.7204 |
| V2 | $112.9200 | $87.8133 | $62.7065 | -$12.6137 |
| V3 | $110.0774 | $84.3685 | $58.6596 | -$18.4671 |

The Aave USDC lending comparison previously reported in the whitepaper is an **indicative external benchmark only**. Its exact daily APY input series is not included in the frozen archive, so it is not included in the reconciled strategy table and cannot be independently reproduced offline from this repository.

## Quick start

1. Open `notebooks/Adaptive_Basis_Trading_Research.ipynb` in Google Colab.
2. Install/use the upstream [`fractal-defi`](https://github.com/Logarithm-Labs/fractal-defi) package as described in the notebook.
3. Configure provider credentials through Colab secrets or environment variables. Never commit API keys, tokens, cookies, or `.env` files.
4. Run the main notebook workflow in order. The results in this repository correspond to its saved fixed-quantity accounting outputs before the long hash separator.
5. Validate the bundled data with `python scripts/validate_frozen_data.py data` from the repository root.

## Strategy overview

- **Passive:** continuously hold 1 ETH long spot and 1 ETH short perpetual, without intermediate rebalancing.
- **V1:** enter when the mean of the four latest funding observations is positive; exit after two consecutive negative funding decisions.
- **V2:** V1 plus a positive-basis requirement at entry.
- **V3:** V2 with a volatility multiplier based on lagged 30-bar normalized-basis volatility; the target is calibrated on the training sample only.

The decision interval is four hours. The sample is chronologically split into training and OOS periods; exact dates and assumptions are documented in the whitepaper.

## Data and reproducibility

The bundled `data/` directory contains the four CSV files from the supplied strategy sample archive, the original ZIP, and SHA-256 checksums. See `data/README.md` and `documentation/reproducibility.md` for coverage and validation notes. The Aave APY series is the remaining external data gap.

## Important limitations

The backtest does not model executable bid/ask quotes, order-book depth, slippage, partial fills, latency, market impact, gas, exchange outages, collateral haircuts, liquidation thresholds, or all venue-native funding settlement details. The spot series is a Uniswap V3 proxy matched to funding events. A single chronological OOS window and one volatility calibration do not establish robustness across regimes. The fee sensitivity table is a modeled cost stress test, not a substitute for execution simulation.

## LLM-assisted workflow

The project conversations are indexed in [`LLM_TRANSCRIPT.md`](LLM_TRANSCRIPT.md), which contains 19 shared ChatGPT conversation links. If the course requires a full downloadable transcript rather than share links, export and include the actual transcript files before submission.

## License and data rights

No open-source license is asserted for third-party data or upstream `fractal-defi`. Before publishing raw data, verify each provider's terms. Add a project license only after deciding the intended reuse terms.

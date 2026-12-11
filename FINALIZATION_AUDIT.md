# Finalization audit — 11 December 2026

## Reconciled results

The reported headline results are taken from the saved **fixed-quantity accounting** output in the main notebook workflow before the long hash separator (the fixed-quantity results and fee-sensitivity outputs). The later appended cells are not used as the source for these headline figures.

The following files have been reconciled to those saved outputs:

- `results/oos_performance.csv`
- `results/fee_sensitivity.csv`
- `whitepaper/whitepaper_ru_revised.docx`
- `whitepaper/whitepaper_ru_revised.pdf`
- `README.md`

At 1 bp per fill, net PnL is Passive $92.5882, V1 $70.8828, V2 $87.8133, and V3 $84.3685. Passive has the highest net PnL and lowest turnover; V2 has the highest Sharpe (2.6361); V3's maximum drawdown is -0.7404% of reference capital versus -0.7687% for V2. At 5 bp, all adaptive variants are negative while Passive remains positive. See the CSV files for the complete values.

## Frozen data

The supplied strategy archive and its four extracted CSVs are included in `data/`, alongside the original ZIP and SHA-256 manifest. All five hashes in `data/SHA256SUMS.txt` were verified. The bundled CSV row counts were also validated: spot 25,558; perpetual 4,937; funding 20,035; aligned prices 4,934.

## Remaining data gap

The archive does not contain a frozen Aave V3 USDC APY time series. The earlier Aave benchmark values therefore cannot be reproduced fully offline and have been removed from the reconciled strategy comparison. They are documented as an external reference explored during development, not as validated results.

## Whitepaper

The revised Russian DOCX and PDF contain the reconciled results, clearer displayed equations, expanded fee sensitivity (0/1/2/5 bp), detailed PnL decomposition, risk/return interpretation, execution-cost discussion, funding-timing checks, walk-forward robustness recommendations, and explicit interpretation boundaries. The regenerated PDF is five content pages. The added material uses the previously underfilled final page area; all five pages have substantive content and the PDF remains within the assignment limit.

## LLM transparency

`LLM_TRANSCRIPT.md` indexes 19 shared ChatGPT conversation links. The assignment asks for the full conversation transcript; shared links may not satisfy that requirement if downloadable transcript files are expected. Export and include the actual transcript if required by the instructor.

## Scope and limitations

The reported backtest remains a historical research exercise. It does not model executable bid/ask quotes, slippage, order-book depth, partial fills, latency, market impact, gas, exchange outages, collateral haircuts, or liquidation mechanics. One chronological OOS window does not establish robustness across regimes. The repository has not been pushed to GitHub; the ZIP is prepared for user review and upload.

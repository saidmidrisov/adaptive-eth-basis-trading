# Reproducibility and current audit status

## Frozen inputs included

The repository includes the supplied intermediate strategy archive and its four extracted CSVs: `spot_hourly.csv` (25,558 rows), `perpetual_4h_raw.csv` (4,937 rows), `funding_hourly.csv` (20,035 rows), and `aligned_price_data.csv` (4,934 rows). `original_strategy_sample_data.zip` is retained unchanged. SHA-256 hashes are recorded in `data/SHA256SUMS.txt`; run `sha256sum -c SHA256SUMS.txt` from the `data/` directory to verify file integrity.

These frozen files document the supplied input snapshot. The notebook's fixed-quantity headline outputs are saved in the main workflow before the long hash separator. `results/oos_performance.csv` and `results/fee_sensitivity.csv` are reconciled to those saved outputs. Later appended notebook cells are not used as the source for reported headline metrics.

## Remaining data limitation

The archive does not contain a frozen daily Aave V3 USDC APY series. The earlier Aave benchmark values therefore cannot be reproduced fully offline and have been excluded from the reconciled strategy comparison. Add the exact daily APY observations, retrieval timestamp, source endpoint, and checksum before restoring it as a quantitative benchmark.

## Notebook and environment

The notebook contains 196 cells. The reported strategy results are taken from the executed fixed-quantity accounting outputs in the main workflow before the long hash separator (results and fee sensitivity). Later appended cells are outside the selected analysis workflow. The saved notebook records Python 3.13.18, `fractal-defi` 1.4.0, pandas 3.1.2, and NumPy 2.4.6 in its setup outputs; these are recorded observations, not a fully locked environment. Pin the exact upstream `fractal-defi` commit and dependency versions before claiming bit-for-bit reproducibility.

## Secrets and execution caveats

Use Colab Secrets or environment variables for provider credentials. Never commit API keys, `.env`, wallet seed phrases, private keys, or authenticated request headers. The backtest does not reproduce live order execution, bid/ask, slippage, market impact, or liquidation mechanics.

## LLM transparency

`LLM_TRANSCRIPT.md` indexes 19 shared ChatGPT conversation links. The assignment asks for the full conversation transcript; shared links are an index and may not satisfy that requirement if the instructor expects downloadable transcript files. Export and include the actual transcript if required.

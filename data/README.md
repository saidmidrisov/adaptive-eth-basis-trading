# Frozen input data

The archive supplied for this project **is sufficient to populate the strategy data folder**. It contains the four CSVs below. They are copied here unchanged, and the original ZIP is retained for provenance.

| File | Rows | Purpose |
|---|---:|---|
| `spot_hourly.csv` | 25,558 | Hourly ETH/USD spot reference series. |
| `perpetual_4h_raw.csv` | 4,937 | Raw 4-hour ETH perpetual OHLCV candles. |
| `funding_hourly.csv` | 20,035 | Hyperliquid funding observations. |
| `aligned_price_data.csv` | 4,934 | Aligned spot/perpetual close prices and basis. |

## Notes

- Timestamps are UTC.
- `funding_hourly.csv` includes the source-export index column `Unnamed: 0`; it is retained rather than silently altered.
- `aligned_price_data.csv` is a derived convenience file; the raw spot and perpetual files are also included.
- The archive does **not** contain a frozen Aave USDC APY history. The Aave benchmark is therefore not fully reproducible offline from this data folder alone; export and include the exact APY observations used in the paper before treating that benchmark as fully frozen.
- CSV contents are supplied data, not a guarantee that every upstream API observation is executable or exchange-native. See the methodology and limitations sections.

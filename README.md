# SOL Tomorrow: The Sharpest One-Line Call

![SOL](https://img.shields.io/badge/SOL-USD-blue)
![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)

One sentence, one exact SOL/USD price call for tomorrow, one catalyst.

## The call

> SOL/USD slides to $57.40 on Friday, December 11, 2026, as post-FOMC selling forces trapped longs to unload into thin bids, where dealers absorb the sweep.

Built from a curated snapshot (10 Dec 2026 ~19:58 WIB, CoinGecko):
SOL $59.95 (−3.01% 24h), BTC $48,198, ETH $1,472.47. SOL is down 13% in
7 days, failed twice to hold above $62, and BTC faded after tapping
$50,400, with Fear & Greed at 5 (Extreme Fear) into the US CPI release and
the FOMC meeting. The level is mechanical: $59.95 × (1 − 4.25%) = $57.40.

## Run

```sh
python3 main.py
```

Writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). Pure Python standard library — no network, no LLM,
no randomness — so every run is byte-identical.

## License

MIT — see [LICENSE](LICENSE).

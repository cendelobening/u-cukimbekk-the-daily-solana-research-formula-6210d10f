#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the formula to /output/entry.txt (OUTPUT_DIR override for local
testing). Standard library only.
"""

import os

FORMULA = (
    "DAILY SOL LOOP 06:00 UTC, hourly re-checks, weekends too: 1) Pull SOL price/vol "
    "(CoinGecko, Binance WS), on-chain tx/TVL (Solscan, Dune), funding "
    "(Coinglass), sentiment (LunarCrush). 2) Compute 24h %chg, volume "
    "z-score vs 30d, DEX vol vs 7d median, whale tx >$1M (Helius). 3) Signal "
    "only if 2+ confirm: |chg|>5% AND vol z>2, or whale flow >$5M/h. 4) "
    "Alert Telegram + PagerDuty: sev-1 whale+price, sev-2 rest; dedupe "
    "(signal,asset) 4h unless +3% move; quiet-day digest 18:00 UTC. 5) 429 "
    "-> 60s backoff, cap 10 req/min/source; retry 3x, cache last-good, "
    "missing feed pages on-call; log SQLite."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()

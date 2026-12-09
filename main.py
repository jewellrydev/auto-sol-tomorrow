"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence: an exact SOL/USD price call for Thursday 10 December
2026 plus the single catalyst behind it.

Derivation (live data fetched 2026-12-09 ~23:15 WIB):
- CoinGecko: SOL $62.51, +6.35% in 24h (Dexscreener confirms $62.46).
- SoSoValue via CoinPulseHQ/FXStreet: US spot SOL ETFs saw $12.22M net
  outflow on Tue 8 Dec 2026, the largest single-day withdrawal since
  Nov 10, led by Fidelity FSOL (-$9.3M) and Bitwise BSOL (-$2.5M);
  30-day net flow -$49.3M, total ETF assets $836.3M.
- At ~$62.50, $12.2M of redemptions forces funds to sell ~195,000 SOL.
  Dexscreener 24h SOL/USDC volume is $74.6M, so that forced selling is
  ~16% of a day's volume: the bounce gives it back and SOL retests the
  $59.55 level it traded at when the outflow printed. Target $59.50.
"""

import os

ENTRY = (
    "SOL closes Thursday at $59.50 as Tuesday's $12.2M ETF redemptions "
    "\u2014 Fidelity's FSOL alone dumping 154,000 SOL \u2014 force sales "
    "into a $74.6M daily market."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""BTC tomorrow (2026-12-09) price call.

Context considered (2026-12-08): BTC crashed from ~$59,700 on Dec 1 to a
$40,833 low on Dec 5, then rebounded to ~$47,800, briefly breaking $48,000
intraday. $50,000 is the round-number resistance lost in the crash;
~$45,850 (Dec 7 low) and $45,000 are the supports below.

Why this call: after a ~32% five-day flush to $40,833, BTC has reclaimed
$47,800 and poked above $48,000 — shorts who chased the breakdown are
trapped under the Dec 7 high ($48,767), and thin post-crash books mean
their covering, not fresh buying, is the fuel. That squeeze overshoots
the obvious $50,000 magnet to $50,800 before it stalls. An hourly close
below $46,400 (under the Dec 7 open) proves the bounce was only a dead-cat
pause, so that is the exact invalidation.
"""

import os

CALL = (
    "Tomorrow BTC squeezes through $48,767 to $50,800, reclaiming $50,000, "
    "as trapped shorts cover into thin post-crash liquidity. "
    "Dead on any hourly close below $46,400."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()

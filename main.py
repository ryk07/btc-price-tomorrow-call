#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Deterministic entry program (stdlib only). Writes a single exact BTC
price call for the Binance BTC/USDT daily close at 00:00 UTC on
2026-12-07, plus one sentence of concrete reasoning, to
/output/entry.txt.

Call (researched 2026-12-05 ~23:20 WIB): BTC crashed from $52,504 to
a $40,833 low on Dec 5 in the largest liquidation cascade on record
($3.76B liquidated Dec 4, $3.32B of it longs), then bounced to ~$42,900.
The $41,541 low held twice, so forced selling is exhausted and
short-covering plus dip-buying carry price back toward a partial
retracement, stalling just below the $45,500 Dec 4 close.
"""

import os
from pathlib import Path

# The call: one exact price, one concrete reason.
PRICE_USD = 44350
REASON = (
    "The $41,541 low held twice after $3.76B liquidation "
    "cascade flushed leveraged longs, so short-covering and dip-buying "
    "lift BTC to a 30% retracement of the $52,504-$40,833 crash, "
    "stalling under the $45,500 Dec 4 close."
)

ENTRY_TEXT = f"Bitcoin's Binance BTC/USDT daily close tomorrow is ${PRICE_USD:,}. {REASON}"


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT)
    print(f"chars: {len(ENTRY_TEXT)}")


if __name__ == "__main__":
    main()

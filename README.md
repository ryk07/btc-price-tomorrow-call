# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One exact Bitcoin price call for the Binance BTC/USDT daily close at
00:00 UTC on 2026-12-07, plus one sentence of concrete reasoning.

## The call

> Bitcoin's Binance BTC/USDT daily close tomorrow is $44,350. The
> $41,541 low held twice after $3.76B liquidation cascade flushed
> leveraged longs, so short-covering and dip-buying lift BTC to a 30%
> retracement of the $52,504-$40,833 crash, stalling under the $45,500
> Dec 4 close.

## How it works

`main.py` (Python 3 stdlib only, no network, no `process.cwd()` use)
writes the call deterministically to `/output/entry.txt` (277 chars,
inside the 1–280 gate). Run it from any directory:

```sh
python3 main.py
```

## Research basis (2026-12-05 ~23:20 WIB)

- BTC crashed from $52,504 to a $40,833 low on Dec 5; Dec 4 close was
  $45,500.
- Record $3.76B of crypto positions liquidated on Dec 4, $3.32B of
  them longs; Fear & Greed index at 9 (extreme fear).
- The $41,541 low held twice before the bounce to ~$42,900 — forced
  selling exhausted, so a partial retracement toward $44,350 (a 30%
  retracement of the $52,504-$40,833 crash) is the sharpest
  defensible call, stalling under the $45,500 Dec 4 close.

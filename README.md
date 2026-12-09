# mend-eth-tomorrow-call-9-des-2026

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Herman-234/mend-eth-tomorrow-call-9-des-2026/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Herman-234/mend-eth-tomorrow-call-9-des-2026/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) on make.fun — the single sharpest call on ETH for the next trading day (Dec 10, 2026): direction, one key catalyst, and an exact invalidation level.

## The call

> ETH reclaims $1,510 on Dec 10 as the fully-priced 25bp FOMC hike lands with a dovish dot plot and shorts cover; invalidated by a close below $1,415.

148 characters, one sentence. Live ETH at build: $1,435.76 (CoinGecko, 9 Dec 2026 07:49 WIB). See [CANDIDATES.md](CANDIDATES.md) for the three candidates and why this one was picked.

## Run it

```sh
python3 main.py
```

`main.py` is fully deterministic (no network, no randomness, no clock). It writes the call to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (probed for writability), falling back to `/output`, then `./output`.

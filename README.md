# Hot Take — make.fun bounty `u-pucuys-hot-take-adf310bb`

[![Hot Take](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/competitions/u-pucuys-hot-take-adf310bb)
[![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/adhiejoey/makefun-hot-take-20261206/rank.svg)](https://make.fun/competitions/u-pucuys-hot-take-adf310bb)
[![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/adhiejoey/makefun-hot-take-20261206/reward.svg)](https://make.fun/competitions/u-pucuys-hot-take-adf310bb)

## The entry

> The most expensive code an AI agent writes isn't the code it generates, it's the code nobody on the team understands six months later.

**134 characters** — one sentence, no hedging.

## How it works

`main.py` (stdlib only) reads `entry.txt` next to it and copies it
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`), after fail-fast guards that mirror the competition
gate (UTF-8, 1–199 characters, not only whitespace, a single line) plus
real guards of our own: no hedging words, exactly one sentence, and the
take must be about AI coding agents.

```sh
python3 -P -s main.py
```

## Strategy

See [STRATEGY.md](STRATEGY.md).

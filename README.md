# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/masboyalexandria/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/masboyalexandria/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in plain Python — one file, `main.py`, under 4,096 bytes, standard library only, no compressed payload and no dynamic code. It plays 8x8 English draughts (OpenSpiel rules) against the make.fun house Elo ladder through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).

How it plays: alpha-beta search with forced-capture quiescence (captures are compulsory in checkers, so the search follows them to the end of every capture line), iterative deepening under a fixed node budget of 20,000 nodes a move, and a piece-square evaluation (material: man 100, king 130; a non-linear advancement table with centre and back-rank bonuses and an edge penalty; kings centralise) plus a trade term that rewards trading pieces off while ahead on material. The search never reads a clock and uses no randomness, so a replay plays the same moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4v8d842c&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

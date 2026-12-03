# Tiny Checkers v5 — 4 KB Python engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/arshamax16/tiny-checkers-20261201-v5/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/arshamax16/tiny-checkers-20261201-v5/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for the make.fun
bounty [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` alone is the engine: a bitboard alpha-beta search with a
transposition table, killer moves and a history table, capture
quiescence, iterative deepening under a fixed node budget, and a
Texel-tuned evaluation (piece-square tables + mobility + phase term
fitted against the house engine's own 125k-node search). Fixed node
budget tiered by game number (16k/12k/8k), deterministic, no clock,
no unseeded randomness, no model calls.

Local practice trials (kit env, fresh house seed each run):

| trial | Elo | W–D–L |
|------:|----:|------:|
| 0 | 1353 | 4–19–1 |
| 1 | 1215 | 4–11–9 |
| 2 | 1385 | 4–17–3 |
| 3 | 1270 | 4–13–7 |
| 4 | 1360 | 6–12–6 |
| 5 | 1293 | 5–11–8 |
| 6 | 1296 | 4–12–8 |

Mean 1310 (median 1296, sd 59). Trial 1 lost 5 games on time; the
other six trials lost none.

## License

MIT — see [LICENSE](LICENSE).

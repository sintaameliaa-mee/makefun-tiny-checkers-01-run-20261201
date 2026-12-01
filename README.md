# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sintaameliaa-mee/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sintaameliaa-mee/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A from-scratch English draughts engine in one 4 KB Python file, built for the
make.fun `tiny-checkers-01-run-20261201` bounty.

## How it plays

`main.py` is the whole engine: Python 3.13 stdlib only, no other files. It
plays 8x8 English draughts (OpenSpiel dialect: Black first, compulsory
captures, multi-jumps, crowning ends the move, no flying kings) over HTTP
(`MAKEFUN_ENV_URL`).

- **Board:** 64-bit bitboards; a diagonal step is a constant offset.
- **Moves:** per-piece scan, precomputed jump tables; captures compulsory,
  multi-jumps recurse with the moving piece lifted.
- **Search:** negamax alpha-beta, iterative deepening to a fixed node budget
  per move (deterministic, never wall-clock), bounded transposition table
  (reset each game), killers, history, capture-first ordering, quiescence
  through forced captures.
- **Evaluation:** man 100 / king 165, piece-square tables (advancement,
  centre, edge, back-rank), king centralisation. Scores are side-to-move;
  mate scores are ply-adjusted.
- **Determinism:** fixed node count, no randomness, no model calls — a
  replayed trial reproduces every move exactly.

## Practice results (local, seed `test-seed-1`)

Node budget 10,000/move, 3 trials: Elos 1,273 / 1,186 / 1,212 — **mean
~1,224** (16W / 45D / 11L over 72 games). Per level (W-D-L): depth-2 1-0-0,
depth-4 1-0-0, depth-6 6-17-1, depth-8 7-18-4, nodes-32k 1-9-3, nodes-125k
0-1-2, nodes-125k+1 0-0-1. Beats depth-6 and depth-8, about even with
nodes-32k, loses to nodes-125k+. Clock: mean ~252 s of 360 s; slowest move
2.4 s (limit 10 s). No illegal or refused moves.

## Size

- `main.py`: 4,061 bytes (limit 4,096); repo total under the 8,192 cap.

## Run it

```
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

`CHECKERS_NODES` overrides the node budget (default 10000).

## License

MIT — see `LICENSE`.

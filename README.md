# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/liefdz/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/liefdz/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in one small Python file. It talks to the
game server over HTTP, looks ahead many moves, and picks the move it thinks is
best. Everything fits in `main.py` (about 4 KB) and uses only the Python
standard library.

Built on make.fun for this bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201

## Approach

- The board is four 32-bit integers (bitboards): black men, black kings,
  white men, white kings, one bit per dark square.
- Move generation follows the rules exactly: captures are mandatory,
  multi-jumps must continue with the same piece, captured pieces are removed
  at once, and promotion ends the move.
- Search is negamax with alpha-beta pruning, a transposition table, a
  captures-only quiescence search, and iterative deepening up to a fixed
  budget of 6,000 nodes per move. The fixed node budget keeps play fully
  deterministic (no clock, no randomness) and fast: about 0.09 seconds per
  move in local tests.
- Evaluation counts material (man 100, king 300) plus small bonuses for
  advancing men, central squares, back-rank guards, and mobility, with a
  penalty for kings on the edge. The 40-ply no-capture draw and the 400-ply
  cap are modelled inside the search.
- At the root the engine only ever plays a move from the server's
  `legal_moves` list, falls back to the first legal move on any error, and
  resigns hopeless positions (score below -700 after ply 24) to save trial
  time.

## Run it

Point the engine at the game environment and run it:

```bash
MAKEFUN_ENV_URL=http://localhost:8000 python3 -P -s main.py
```

The engine then plays game after game until the server replies
`{"status": "done"}`.

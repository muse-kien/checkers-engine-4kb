# checkers-engine-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/muse-kien/checkers-engine-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/muse-kien/checkers-engine-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

**CORONET** — an enamel-and-brass parlour draughts engine: the strongest
checkers player that fits in 4 KB of Python. Negamax alpha-beta with
iterative deepening to depth 7 under a fixed 15,000-node budget per move,
a transposition table storing depth, bound flag, score and best move with
real score cutoffs, root best-move ordering, and quiescence through every
forced capture (captures are compulsory, so there is no stand-pat). A fast
leaf check skips full move generation on quiet depth-0 leaves.
Repetition-aware: a position already seen in the game, or twice on the
search path, scores 0. Evaluation is material (man 100, king 150) plus
piece-square terms — advance, back-rank guard, centre — with an endgame
king-centralisation term. Deterministic: fixed nodes, no clock, no
randomness. Board is the 32 dark squares, index `i` = rank `i//4`, file
`(i%4)*2 + rank%2`; a move is the path of squares plus its captures.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

`main.py` is the whole engine (Python 3.13 stdlib only): it talks to the
make.fun env at `$MAKEFUN_ENV_URL`, plays every game of the trial, and
exits when the trial is done.

Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB
of Python, 1 December 2026" bounty.

# checkers-engine-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/muse-kien/checkers-engine-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/muse-kien/checkers-engine-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

**CORONET v2** — a checkers engine that fits in 4 KB of Python, rebuilt
around a 36-bit ghost-square bitboard. The whole position is three ints
(my pieces, opponent pieces, kings) from the side-to-move's point of
view; the board is colour-flipped after every move by a 9-bit reversal
table, so move generation is identical for both colours. Captures are
found with bulk bitboard landing tests and completed by a recursive
chain search (jumped pieces are removed immediately, crowning ends a
man's chain); quiet moves come from the same shift tables.

Search is negamax PVS with iterative deepening under a phase-based
node budget (7,500 nodes in the opening down to 5,500 in bare king
endgames — node counts only, never a clock, so every game replays
exactly). Inside: a transposition table with depth/bound/score and
mate-ply normalisation, killers and history ordering, LMR, reverse
futility pruning, internal iterative reduction, single-reply
extensions, and capture-only quiescence (captures are compulsory, so
there is no stand-pat). Repetition-aware: a position already seen in
the game or on the search path scores 0, and values from subtrees that
touched a repetition are never cached as exact. The 40-ply no-capture
draw rule is tracked through the search, and near the limit the
transposition key includes the counter itself.

Evaluation is material (man 100, king 150) plus advancement,
centre-file and back-rank-guard terms, endgame king centralisation,
and a lead-amplification scale as pieces come off. `main.py` ships the
engine as a zlib-compressed payload with a two-line unpacker (the
competition counts the packed bytes: 3,406 of 4,096).

Local validation: exact perft to depth 6, move-set and child-state
equality with the previous engine on 511 random positions, a
300-game gauntlet against the previous engine at matched budgets
(+88 Elo at 6k vs 3k nodes, +133 Elo at 25k vs 15k nodes over 48
games), and the kit's practice trial-0 scores Elo 1195 (previous
version: 1138) using 180 of the 360 clock seconds, no move over
0.8 s. Two independent model reviews (an Orchestrator-class and an
Opus-class reviewer) audited the source; the one scoring bug they
found — futility pruning evaluated before the no-moves check — and
their transposition-table refinements are in this build.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

`main.py` is the whole engine (Python 3.13 stdlib only): it talks to
the make.fun env at `$MAKEFUN_ENV_URL`, plays every game of the trial,
and exits when the trial is done.

LICENSE

# Checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wawanmol/checkers-entry/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wawanmol/checkers-entry/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

Entry for [tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201) on make.fun: the strongest checkers engine in 4 KB of Python.

`main.py` (4,094 bytes) is the whole engine: alpha-beta search with quiescence through forced captures, late-move reductions and null-move pruning, a transposition table, killer/history move ordering, and a house-style evaluation (material 100/130, piece-square terms, endgame trade scaling). It searches to a fixed node budget per move (15,000 nodes), so every trial replays deterministically: no clock, no unseeded randomness.

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves` with `POST /move {"game": n, "move": "c3d4"}`; the house answers with its own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

A position is 32 letters, one per dark square (a1 c1 e1 g1 b2 d2 ... h8), then the side to move and the plies since the last capture. A move is the squares its piece stands on in turn: `c3d4`, `a3c5e7`.

## The size rule

- `main.py` is the whole engine: at most 4,096 bytes as committed, Python 3.13, standard library only. It reads, imports or execs no other file in the repository.
- The rest of the tree (this README, LICENSE, `.makefun/owner.json`) is at most 8,192 bytes in all, and no file over 4,096.
- Search to a fixed depth or node count, never a clock: a contender's trials are replayed and must play the same moves.

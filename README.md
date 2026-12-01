# Tiny Checkers Engine (4 KB)

A checkers engine (8x8 English draughts) in a single 4,096-byte Python file,
built for the make.fun bounty "The strongest checkers engine in 4 KB of
Python". It plays the house ladder through the env at `MAKEFUN_ENV_URL`.

## Engine

- Negamax alpha-beta with iterative deepening to a fixed node budget
  (24,000 nodes a move; less in long games), so play is deterministic.
- Quiescence search through forced captures; transposition table with
  exact/lower/upper bounds; killer moves + history heuristic.
- Evaluation: material (man 100, king 200), man advancement, king
  centrality, back-rank guard; the 40-ply no-capture draw rule is modelled
  in the search (a line that runs out the count scores a draw).
- Protocol: `POST /game {}`, `POST /move {"game": n, "move": "c3d4"}`.

## Files

- `main.py` — the whole engine (4,079 bytes), Python 3.13 stdlib only.
- `LICENSE` — MIT.

Measured locally against the kit's own env + house ladder (practice
instances trial-0 and trial-1, official kit scorer): **mean Elo 1067**
(trial-0: 1066, 3W 13D 8L; trial-1: 1068, 6W 12D 6L; 24 games each, vs
depth-6 / depth-8 / nodes-32k). The house baseline (checkers-lite port,
depth 7) scores only Elo 431 on trial-0 — it burns its 360 s trial clock
by game 9 — so this engine clears the baseline gate by ~635 Elo.

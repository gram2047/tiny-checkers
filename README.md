# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gram2047/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gram2047/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 3,946 bytes of Python (stdlib only, no other files).
It plays 8x8 English draughts through the env (`POST /game`, `/move`),
generating all legal moves itself — compulsory captures, multi-jumps,
crowning ends the move — and searching with:

- Bitboard alpha-beta, iterative deepening to a **fixed 10,000-node**
  budget per move (never wall-clock, so trials replay deterministically).
- A 2^16-entry transposition table (exact / lower / upper bounds, with
  mate-distance adjustment) and the stored move for ordering.
- Move ordering: TT move, captures by value, crowning, history.
- Capture quiescence: the search extends while captures are available.
- Evaluation on the house scale (man 100, king 130): material +
  piece-square terms (man advancement, centre, edge, back-rank; king
  centrality) + a trade term that favours trading when ahead.

## Practice results

Local practice trials (kit env + scorer; house seed varies per run):

- Trial 0: **Elo 1180** (7W/9D/8L; 5W/2D/1L vs depth-6, 1W/7D/4L vs depth-8), 162s of the 360s clock, longest move 0.29s.
- Trial 1: **Elo 1172** (5W/13D/6L; 4W/8D/1L vs depth-6), 174s of the 360s clock, longest move 0.36s.
- The 1-ply greedy starter scores **Elo 0** on the same trial (lost all 4 games, including to the random level). The ungolfed prototype scored 1238; the shipped version trades a little strength for the 4 KB cap.

## Run it

`POST /game {}` starts a game; while `status` is `your_move`, send a `legal_moves` entry with `POST /move {"game": n, "move": "c3d4"}` (multi-jumps run squares together: `a3c5e7`). A position is 32 letters (a1 c1 e1 g1 … b8 d8 f8 h8), then side to move and plies since the last capture.

`main.py` is the whole engine (at most 4,096 bytes as committed, Python 3.13 standard library only; it reads, imports or execs no other file) and searches to a fixed node count, never a clock, so trials replay deterministically.

---

<sub>Entered on [make.fun](https://make.fun/?ref=bwt4x0wk&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

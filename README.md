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

Local practice trials against the house ladder (same kit env + scorer;
practice instances use a random house seed per run, so numbers move a
little between runs):

- Trial 0: **Elo 1180** — 7 won, 9 drawn, 8 lost. 5W/2D/1L vs depth-6,
  1W/7D/4L vs depth-8, 1W/0D/2L vs 32k-node. 162s of the 360s trial
  clock, longest single move 0.29s.
- Trial 1: **Elo 1172** — 5 won, 13 drawn, 6 lost. 4W/8D/1L vs depth-6,
  0W/2D/2L vs depth-8, 1W/1D/1L vs 32k-node, 0W/2D/1L vs 125k-node.
  174s of the 360s trial clock, longest single move 0.36s.
- The ungolfed prototype (same search, plus killer moves and a Zobrist
  table — too big for 4 KB) scored Elo 1238 on trial 0, so the shipped
  version gives up a little strength to fit the size cap.

The 1-ply greedy starter this replaces scores **Elo 0** on the same
trial: it lost all 4 games it played (including to the random house
level), and the trial stopped early on futility. This engine is roughly
1,175 Elo points stronger.

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves`
   with `POST /move {"game": n, "move": "c3d4"}`; the house answers
   with its own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

A position is 32 letters, one per dark square (a1 c1 e1 g1 b2 d2 ...
h8), then the side to move and the plies since the last capture. A move
is the squares its piece stands on in turn: `c3d4`, `a3c5e7`.

## The size rule

- `main.py` is the whole engine: at most 4,096 bytes as committed,
  Python 3.13, standard library only. It reads, imports or execs no
  other file in the repository.
- Search to a fixed node count, never a clock: trials are replayed and
  must play the same moves.

---

<sub>Entered on [make.fun](https://make.fun/?ref=bwt4x0wk&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

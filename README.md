[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/markxtime/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/markxtime/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

A checkers engine (English draughts, OpenSpiel rules) in one Python file
under 4,096 bytes. It plays the make.fun house ladder through the env at
`MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move`
plays a move.

## How it plays

- Bitboard move generator: compulsory captures with full multi-jump
  sequences, crowning ends the move, exactly the env's rules.
- Negamax alpha-beta with iterative deepening to a fixed budget of
  20,000 nodes a move (never a clock), a transposition table (cleared
  each game and capped at 100,000 entries), killer moves and a history
  table, and capture extensions past the depth limit so a leaf never
  has a capture to make.
- Evaluation: material (man 100, king 130) plus piece-square terms and
  the house's trade term, which rewards the side ahead as pieces come
  off. Draws by the 40-ply no-capture rule and the 400-ply cap are
  scored 0 inside the search.
- Deterministic: the same position always gets the same move, so a
  trial's replay matches. No model calls, no randomness, standard
  library only, and it reads no file but the env.

## Grade it locally

From the competition kit, with Docker or the process driver:

    node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver process

## Practice result

Mean Elo **1286** over all 7 practice trials (1250–1325 per trial;
trial-0 measured 1275 locally and 1326 under `grade-local` on a
different house-seed draw). The submitted 20,000-node setting uses
198–223 s of the 360 s clock per trial, max move ~420 ms. Earlier
runs at other settings: 1169 at 12,000 nodes, 1292 at 25,000 nodes
(think 315 s — too close to the clock, hence the submitted 20,000).
See BUILD_LOG.md in the project workspace for the full run table.

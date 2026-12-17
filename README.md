# maze-shortest-path-solver

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/mift2609/maze-shortest-path-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/mift2609/maze-shortest-path-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast maze shortest-path solver in pure Python 3.13 (standard library
only), built for make.fun's "Fastest Python 3.13 Maze Shortest-Path
Solver" bounty.

## How it works

Bidirectional breadth-first search, one whole level at a time, always
expanding the smaller frontier. Each maze becomes a byte grid with a
wall row padded above and below; the newline at each row's end is
itself a wall, so no move can wrap around an edge and the inner loop
needs no bounds checks. The grid bytes are mutated in place as the
visited set. A maze with no walls at all is answered directly with
the Manhattan distance.

## Run

`python3 main.py` reads the single `.in` file in `$MAKEFUN_INPUT_DIR`
(default `/input`), holding one or more mazes separated by an empty
line, and writes one answer per maze to the matching `.out` file in
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

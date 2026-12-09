# Shortest Path Blitz — One Search per Source

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/berkahmuse/shortpath1511-berkahmuse-2/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/berkahmuse/shortpath1511-berkahmuse-2/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Competition: https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

## Design

Queries are grouped by their source node, so each distinct source costs
exactly one binary-heap Dijkstra search no matter how many targets are
asked from it. A search stops the moment its last asked target is settled,
never exploring past the answers it owes. The distance array is allocated
once and reset through the list of nodes the previous search touched, so
many-source cases pay no fresh O(N) list per source. Weights and answers
are exact Python integers, so totals past 2^53 stay precise; zero-weight
edges, parallel edges, self-loops and unreachable targets (-1) are all
handled by the plain non-negative-weight search.

## Running it

```sh
python3 main.py
```

Reads the single case in `/input/<id>.in` and writes `/output/<id>.out`
(redirect locally with `INPUT_DIR` / `OUTPUT_DIR`). Python 3.13 standard
library only; repeated runs are byte-identical.

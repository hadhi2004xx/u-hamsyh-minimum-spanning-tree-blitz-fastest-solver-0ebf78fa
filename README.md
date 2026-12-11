# Minimum Spanning Tree Blitz solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hadhi2004xx/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hadhi2004xx/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight in pure Python 3.13, standard
library only. Entry for the make.fun bounty
[u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Approach

- Kruskal over edges sorted by exact integer weight (index sort with a
  C-level key), union-find with union by size and iterative path
  compression, early stop once the tree spans.
- Header fast paths: one vertex answers 0, fewer edges than n-1 answers -1.
- Isolated-vertex pre-check answers -1 without sorting.
- Dense graphs use two-phase Kruskal: sort a light prefix chosen by a
  sample quantile, then sort only edges crossing the prefix components.
  Intra-component edges can never enter the tree later, so this is exact.

Weights up to 2^62-1 and totals past 2^63 stay exact Python integers
end to end. Loops and parallel edges are handled, disconnected graphs
answer -1.

## Run

The grader mounts one case at `/input/<id>.in`; the program writes the
answer to `/output/<id>.out`. For local runs, `MAKEFUN_INPUT_DIR` and
`MAKEFUN_OUTPUT_DIR` override those directories.

```sh
python3.13 main.py
```

Verified against the kit examples, a brute-force Prim reference on
random and dense graphs (loops, parallel edges, equal weights, weights
near 2^62), and generated graphs matching the hidden test shapes.

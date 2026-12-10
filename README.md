# Minimum Spanning Tree Blitz: Fastest Solver Wins

![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/alfian-triadi/mst-blitz/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/alfian-triadi/mst-blitz/reward.svg)

Entry for the [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins".

`main.py` (Python 3.13, standard library only) reads the graph from the
only file in `/input` (`<id>.in`: first line `n m`, then `m` lines
`u v w`) and writes the exact total weight of a minimum spanning tree
to `/output/<id>.out`, or `-1` when the graph is not connected.

Algorithm: Kruskal tuned for CPython — bulk integer parsing with
`map(int, data.split())`, edges packed into single ints
`(w << 32) | (u << 16) | v` for a fast plain-int sort (or weight
buckets when all weights are tiny), and union-find with path halving
and union by size, stopping as soon as `n - 1` edges are taken.

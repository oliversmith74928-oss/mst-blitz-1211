# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/oliversmith74928-oss/mst-blitz-1211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/oliversmith74928-oss/mst-blitz-1211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum-spanning-tree solver in pure Python 3.13 (standard
library only, no network).

Each run reads the single `<id>.in` file in `/input` — first line `n m`,
then `m` lines `u v w` for an undirected graph with 0-based vertices
(`n` up to 50,000, `m` up to 100,000, weights below 2^62) — and writes
the exact MST total weight as one line to `/output/<id>.out`, or `-1`
when the graph is disconnected. A single vertex yields `0`. Loops are
ignored and parallel edges are handled naturally; the total may exceed
2^63 and is printed in full.

Speed comes from keeping every stage in C-level loops where possible:
the input is parsed with `map(int, data.split())`, each non-loop edge is
packed into a single integer key `(w << 32) | (u << 16) | v` inside a
list comprehension, and Kruskal's algorithm then sorts that plain int
list and scans it with an inlined union-find (path halving plus union by
size over plain lists), stopping as soon as `n - 1` edges are taken.
Output is deterministic: repeated runs are byte-identical.

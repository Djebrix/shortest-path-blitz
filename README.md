# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Djebrix/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Djebrix/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact shortest-path solver for the make.fun "Shortest Path Blitz"
competition. Reads one case from `/input/<id>.in` and writes one answer per
query (least total weight, or `-1` if unreachable) to `/output/<id>.out`.

## Method

- **One Dijkstra per distinct source** (binary heap via `heapq`), never one
  per query. Queries are grouped by source, then by target, so repeated
  `(s, t)` pairs are answered once.
- **Early stop:** each run ends as soon as every target asked from that
  source is settled.
- **No per-source O(N) reset:** distances live in a single array guarded by
  a generation stamp, so a run only touches nodes it actually reaches.
- **Exact integers throughout** (no floats — path totals can exceed 2^53),
  zero-weight edges and self-loops handled by plain Dijkstra.
- **Fast I/O:** the whole input is parsed in one `map(int, data.split())`
  pass; answers are joined and written in a single write. `s == t` answers
  `0` without a search.

Python 3.13, standard library only, no network.

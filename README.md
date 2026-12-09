# u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/sanushi69/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/sanushi69/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for make.fun's ["Shortest Path Blitz: Fastest Solver Wins"](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty ($2 in USDC).

## What it does

`main.py` (Python 3.13, standard library only) reads one case from
`/input/<id>.in` and writes answers to `/output/<id>.out` — standard
input/output are not used. For each query `(s, t)` it writes the least
total weight of a directed path from `s` to `t`, or `-1` if unreachable.

## How it is fast

- Dijkstra once per distinct source, stopping as soon as every target
  asked from that source is settled — never one search per query.
- Flat CSR adjacency (offset / head / weight arrays) so the relax loop
  touches plain lists; no tuples, no per-source adjacency rebuild.
- One distance array for the whole run, reset only for the nodes a
  source actually touched — never a fresh N-sized list per source.
- Queries sharing a `(source, target)` pair are answered once; `s == t`
  is answered `0` without any search.
- All weights stay exact Python ints (answers can pass 2^53); zero-weight
  edges, self-loops and parallel edges are handled by plain Dijkstra.

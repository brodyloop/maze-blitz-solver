# 64-Maze Blitz: Bidirectional BFS, Fastest Python Solver

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only) reads a batch of mazes from
`/input/<id>.in` and writes the shortest-path length for each maze (or `-1`
if unreachable) to `/output/<id>.out`.

## Approach

Bidirectional breadth-first search over a flat, wall-padded grid:

- The grid is built at C speed with `bytearray` + `bytes.translate`
  (no per-cell Python loop); `S` and `E` are located with `bytes.find`.
- Two distance arrays and two list-queues with head indices (no `deque`).
- Each step expands the smaller frontier; meeting the other side's
  visited set returns the sum of the two distances.
- Neighbours are `u-1, u+1, u-W, u+W` on the padded grid, so padding
  walls block row-wrap and edge escape.

## Performance

Measured locally on the kit's practice test (40 mazes, ~212k cells):
~62 ms min / ~64 ms median wall time per run, Python startup included —
well under the 0.75 s cap and inside the reference band (0.19–0.22 s).
Correctness verified against a plain reference BFS on 128 generated
mazes (468,774 cells, incl. 2×2, 2×120, 120×2, boxed-S and serpentine
mazes): 0 mismatches.

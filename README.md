# maze-solver-bfs

Maze shortest-path solving - built entirely from scratch - finds
the shortest path through a grid maze using breadth-first search,
guaranteed optimal here since every move costs the same (one step
to an adjacent open cell).

## Decisions worth knowing

- **Why BFS, not DFS**: DFS finds *a* path, often quickly, with no
  guarantee it's shortest - it commits to a direction and only
  backtracks on dead ends. BFS explores in expanding "rings" of
  distance from the start, fully exhausting every cell reachable
  in `k` steps before looking at `k + 1`, so the first time it
  reaches the goal is necessarily via the fewest possible steps.
- **Reconstructing the path for free**: each visited cell records
  which cell discovered it (`came_from`). Walking that chain
  backward from the goal, then reversing it, recovers the actual
  shortest path - a side effect of the traversal itself, no extra
  search needed.

## Usage

```python
from maze_solver_bfs import solve_maze

grid = ["S....", ".###.", ".#...", ".#.#.", "...#G"]
solve_maze(grid, (0, 0), (4, 4))   # shortest path as a list of (row, col) tuples, or None
```

## Tests

`pytest` (6 tests, including a walled-off unreachable-goal case)
plus an end-to-end demo: a warehouse robot routing around shelving,
and a forced-detour maze contrasted against its open equivalent.

- `test_path_length_matches_an_independent_frontier_based_bfs` is
  the strongest available correctness check - across 30 randomly
  generated mazes, the path length must match an independently
  implemented frontier-expansion BFS, the defining guarantee of BFS
  on an unweighted graph.

## Known limitations

- Grid-only, 4-directional movement (no diagonals) - a maze with
  diagonal movement or variable move costs would need a different
  algorithm (such as Dijkstra's or A*) to stay optimal.
- Returns one shortest path, not all of them - when several paths
  tie for shortest, which one comes back depends on traversal order,
  not on any preference between them.

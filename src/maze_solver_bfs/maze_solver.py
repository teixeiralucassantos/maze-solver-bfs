"""Maze shortest-path solving - built from scratch - finds the
shortest path through a grid maze using breadth-first search,
which is guaranteed optimal here because every move costs exactly
the same (one step to an adjacent open cell).

## Why BFS, not DFS

Depth-first search would find *a* path, often quickly, but with no
guarantee it's the shortest one - it commits to a direction and
only backtracks on a dead end, which can wander far out of the way
before stumbling onto the goal. BFS instead explores the maze in
expanding "rings" of distance from the start: it fully exhausts
every cell reachable in `k` steps before looking at any cell
reachable in `k + 1`. The first time it reaches the goal is
therefore necessarily via the fewest possible steps, since every
closer cell was already ruled out or already visited.

## Reconstructing the path, not just its length

Each cell visited records which cell discovered it (`came_from`).
Once the goal is reached, walking backward through `came_from`
from the goal to the start and then reversing that walk gives the
actual shortest path, not just its length - the `came_from` chain
is built for free as a side effect of the BFS traversal itself.
"""

from __future__ import annotations

from collections import deque

__all__ = ["solve_maze"]

_DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def solve_maze(grid, start, goal):
    """`grid` is a list of strings or lists of characters; `'#'`
    marks a wall, anything else is open. `start` and `goal` are
    `(row, col)` tuples. Returns the shortest path as a list of
    `(row, col)` tuples from `start` to `goal` inclusive, or `None`
    if no path exists."""
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    def is_open(cell):
        r, c = cell
        return 0 <= r < rows and 0 <= c < cols and grid[r][c] != "#"

    if not is_open(start) or not is_open(goal):
        return None

    if start == goal:
        return [start]

    came_from = {start: None}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        if current == goal:
            break

        r, c = current
        for dr, dc in _DIRECTIONS:
            neighbor = (r + dr, c + dc)
            if is_open(neighbor) and neighbor not in came_from:
                came_from[neighbor] = current
                queue.append(neighbor)

    if goal not in came_from:
        return None

    path = []
    step = goal
    while step is not None:
        path.append(step)
        step = came_from[step]
    path.reverse()
    return path

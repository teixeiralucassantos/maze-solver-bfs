import random

from maze_solver_bfs import solve_maze


def _is_valid_shortest_path(grid, path, start, goal):
    if path[0] != start or path[-1] != goal:
        return False
    for i in range(len(path) - 1):
        r1, c1 = path[i]
        r2, c2 = path[i + 1]
        if abs(r1 - r2) + abs(c1 - c2) != 1:
            return False
    return all(grid[r][c] != "#" for r, c in path)


def _brute_force_shortest_length(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == "#" or grid[goal[0]][goal[1]] == "#":
        return None
    dist = {start: 0}
    frontier = [start]
    while frontier:
        next_frontier = []
        for r, c in frontier:
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    next_frontier.append((nr, nc))
        frontier = next_frontier
    return dist.get(goal)


class TestBasicPathfinding:
    def test_finds_a_valid_shortest_path_through_a_maze_with_walls(self):
        grid = [
            "S....",
            ".###.",
            ".#...",
            ".#.#.",
            "...#G",
        ]
        start, goal = (0, 0), (4, 4)
        path = solve_maze(grid, start, goal)
        assert path is not None
        assert _is_valid_shortest_path(grid, path, start, goal)

    def test_returns_none_for_an_unreachable_goal(self):
        grid = ["S#G", "###", "..."]
        assert solve_maze(grid, (0, 0), (0, 2)) is None


class TestEdgeCases:
    def test_start_equal_to_goal_returns_a_single_cell_path(self):
        grid = ["S....", ".###.", ".#...", ".#.#.", "...#G"]
        assert solve_maze(grid, (0, 0), (0, 0)) == [(0, 0)]

    def test_a_start_on_a_wall_returns_none(self):
        assert solve_maze(["#.", ".."], (0, 0), (1, 1)) is None

    def test_a_goal_on_a_wall_returns_none(self):
        assert solve_maze(["..", ".#"], (0, 0), (1, 1)) is None


class TestRandomStressAgainstIndependentBfs:
    def test_path_length_matches_an_independent_frontier_based_bfs(self):
        """The core correctness property: the shortest path length
        BFS finds must match an independently implemented
        frontier-expansion BFS, across many randomly generated
        mazes - this is the defining guarantee of BFS on an
        unweighted graph."""
        rng = random.Random(0)
        for _trial in range(30):
            rows, cols = rng.randint(3, 8), rng.randint(3, 8)
            maze_rows = []
            for _ in range(rows):
                row = "".join(rng.choice([".", ".", ".", "#"]) for _ in range(cols))
                maze_rows.append(row)
            maze_rows[0] = "." + maze_rows[0][1:]
            maze_rows[-1] = maze_rows[-1][:-1] + "."
            start, goal = (0, 0), (rows - 1, cols - 1)

            path = solve_maze(maze_rows, start, goal)
            expected_length = _brute_force_shortest_length(maze_rows, start, goal)

            if path is None:
                assert expected_length is None
            else:
                assert expected_length is not None
                assert len(path) - 1 == expected_length

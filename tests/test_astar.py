from starcraft.pathfinding.astar import find_path
from starcraft.pathfinding.grid import Grid


def test_straight_line():
    grid = Grid(10, 10)
    path = find_path(grid, (0, 0), (5, 0))
    assert path[0] == (0, 0) and path[-1] == (5, 0)

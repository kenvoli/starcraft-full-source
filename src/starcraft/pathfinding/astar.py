import heapq


def heuristic(a, b) -> float:
    dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
    return max(dx, dy) + 0.414 * min(dx, dy)


def find_path(grid, start, goal):
    open_set = [(0.0, start)]
    came_from = {}
    g = {start: 0.0}
    while open_set:
        _, cur = heapq.heappop(open_set)
        if cur == goal:
            path = [cur]
            while cur in came_from:
                cur = came_from[cur]
                path.append(cur)
            return path[::-1]
        for nxt in grid.neighbors(*cur):
            cost = g[cur] + (1.414 if nxt[0] != cur[0] and nxt[1] != cur[1] else 1.0)
            if cost < g.get(nxt, float("inf")):
                g[nxt] = cost
                came_from[nxt] = cur
                heapq.heappush(open_set, (cost + heuristic(nxt, goal), nxt))
    return []

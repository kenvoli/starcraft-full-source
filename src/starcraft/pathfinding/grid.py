class Grid:
    def __init__(self, cols: int, rows: int) -> None:
        self.cols, self.rows = cols, rows
        self.blocked = set()

    def walkable(self, x: int, y: int) -> bool:
        return 0 <= x < self.cols and 0 <= y < self.rows and (x, y) not in self.blocked

    def neighbors(self, x: int, y: int):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            if self.walkable(x + dx, y + dy):
                yield x + dx, y + dy

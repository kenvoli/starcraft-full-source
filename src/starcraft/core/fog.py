import numpy as np


class FogOfWar:
    def __init__(self, cols: int, rows: int) -> None:
        self.visible = np.zeros((rows, cols), dtype=bool)
        self.explored = np.zeros((rows, cols), dtype=bool)

    def reveal(self, units) -> None:
        self.visible[:] = False
        for u in units:
            x, y, r = int(u.x), int(u.y), u.sight
            self.visible[max(0, y - r):y + r, max(0, x - r):x + r] = True
        self.explored |= self.visible

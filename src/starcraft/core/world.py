from starcraft.config import MAP_COLS, MAP_ROWS, TICK_RATE
from starcraft.core.economy import Economy
from starcraft.core.fog import FogOfWar
from starcraft.pathfinding.grid import Grid
from starcraft.units.factory import spawn


class World:
    def __init__(self, cols: int = MAP_COLS, rows: int = MAP_ROWS, players: int = 2) -> None:
        self.grid = Grid(cols, rows)
        self.fog = FogOfWar(cols, rows)
        self.units = []
        self.economy = {p: Economy() for p in range(players)}
        self.frame = 0

    @property
    def resources(self) -> dict:
        eco = self.economy[0]
        return {"minerals": eco.minerals, "gas": eco.gas}

    def add(self, kind: str, x: float, y: float, owner: int):
        unit = spawn(kind, x, y, owner)
        self.units.append(unit)
        return unit

    def update(self, dt: float) -> None:
        self.frame += 1
        for owner, eco in self.economy.items():
            for kind in eco.tick():
                self.add(kind, 4 + owner * (self.grid.cols - 8), 4 + owner * (self.grid.rows - 8), owner)
        for unit in self.units:
            unit.update(dt, self)
        self.units = [u for u in self.units if u.hp > 0]
        self.fog.reveal([u for u in self.units if u.owner == 0])

    def train(self, owner: int, kind: str) -> bool:
        return self.economy[owner].train(kind, TICK_RATE)

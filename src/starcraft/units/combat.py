from dataclasses import dataclass

from starcraft.units.unit import Unit


@dataclass
class CombatUnit(Unit):
    kind: str = "soldier"
    armor: int = 0
    attack: int = 6
    range: int = 4
    cooldown: int = 15
    _cooldown_left: int = 0
    target: "Unit | None" = None

    def update(self, dt: float, world) -> None:
        if self._cooldown_left > 0:
            self._cooldown_left -= 1

        if self.target is not None and self.target.hp <= 0:
            self.target = None
        if self.target is None:
            self.target = self._acquire(world)

        if self.target is not None and self._in_range(self.target):
            self.path.clear()
            if self._cooldown_left == 0:
                self._strike(self.target)
            return
        super().update(dt, world)

    def _in_range(self, other: Unit) -> bool:
        dx, dy = other.x - self.x, other.y - self.y
        return dx * dx + dy * dy <= self.range * self.range

    def _acquire(self, world):
        best, best_d = None, float(self.sight * self.sight)
        for u in world.units:
            if u.owner == self.owner or u.hp <= 0:
                continue
            d = (u.x - self.x) ** 2 + (u.y - self.y) ** 2
            if d <= best_d:
                best, best_d = u, d
        return best

    def _strike(self, other: Unit) -> None:
        armor = getattr(other, "armor", 0)
        other.hp -= max(0.5, self.attack - armor)
        self._cooldown_left = self.cooldown

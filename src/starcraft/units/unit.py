from dataclasses import dataclass, field


@dataclass
class Unit:
    x: float
    y: float
    owner: int
    hp: int = 40
    speed: float = 2.8
    sight: int = 7
    path: list = field(default_factory=list)

    def update(self, dt: float, world) -> None:
        if not self.path:
            return
        tx, ty = self.path[0]
        dx, dy = tx - self.x, ty - self.y
        dist = (dx * dx + dy * dy) ** 0.5
        if dist < 0.1:
            self.path.pop(0)
            return
        step = min(self.speed * dt, dist)
        self.x += dx / dist * step
        self.y += dy / dist * step

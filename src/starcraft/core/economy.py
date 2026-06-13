from dataclasses import dataclass, field

from starcraft.units.registry import stats

SUPPLY_PER_DEPOT = 8
BASE_SUPPLY = 10


@dataclass
class Economy:
    minerals: int = 50
    gas: int = 0
    depots: int = 0
    used_supply: int = 0
    queue: list = field(default_factory=list)  # [(kind, frames_left)]

    @property
    def supply_cap(self) -> int:
        return min(200, BASE_SUPPLY + self.depots * SUPPLY_PER_DEPOT)

    def can_afford(self, kind: str) -> bool:
        s = stats(kind)
        return self.minerals >= s.cost and self.used_supply + s.supply <= self.supply_cap

    def train(self, kind: str, tick_rate: int) -> bool:
        if not self.can_afford(kind):
            return False
        s = stats(kind)
        self.minerals -= s.cost
        self.used_supply += s.supply
        self.queue.append([kind, s.build_time * tick_rate])
        return True

    def tick(self) -> list[str]:
        """Advance production by one frame and return finished unit kinds."""
        done = []
        for item in self.queue:
            item[1] -= 1
            if item[1] <= 0:
                done.append(item[0])
        self.queue = [item for item in self.queue if item[1] > 0]
        return done

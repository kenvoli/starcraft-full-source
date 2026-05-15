from starcraft.units.combat import CombatUnit
from starcraft.units.registry import stats
from starcraft.units.worker import Worker


def spawn(kind: str, x: float, y: float, owner: int):
    s = stats(kind)
    if kind == "worker":
        return Worker(x, y, owner, hp=s.hp, speed=s.speed, sight=s.sight)
    return CombatUnit(
        x, y, owner,
        hp=s.hp, speed=s.speed, sight=s.sight,
        kind=kind, armor=s.armor, attack=s.attack, range=s.range, cooldown=s.cooldown,
    )

"""Unit stat table loaded from data/units.json."""
import json
from dataclasses import dataclass
from functools import lru_cache

from starcraft.config import DATA_DIR


@dataclass(frozen=True)
class UnitStats:
    name: str
    hp: int
    armor: int
    speed: float
    sight: int
    cost: int
    supply: int
    build_time: int
    attack: int
    range: int
    cooldown: int


@lru_cache(maxsize=1)
def load_stats() -> dict[str, UnitStats]:
    raw = json.loads((DATA_DIR / "units.json").read_text(encoding="utf-8"))
    return {name: UnitStats(name=name, **fields) for name, fields in raw.items()}


def stats(name: str) -> UnitStats:
    return load_stats()[name]

from dataclasses import dataclass

from starcraft.units.unit import Unit

GATHER_AMOUNT = 5


@dataclass
class Worker(Unit):
    carry: int = 0

    def gather(self, world, amount: int = GATHER_AMOUNT) -> None:
        self.carry = amount

    def return_cargo(self, world) -> None:
        world.economy[self.owner].minerals += self.carry
        self.carry = 0

from starcraft.core.economy import BASE_SUPPLY, Economy
from starcraft.core.world import World


def test_train_spends_minerals_and_supply():
    eco = Economy(minerals=100)
    assert eco.train("worker", tick_rate=1)
    assert eco.minerals == 50
    assert eco.used_supply == 1


def test_cannot_train_without_minerals():
    eco = Economy(minerals=10)
    assert not eco.train("soldier", tick_rate=1)


def test_supply_cap():
    eco = Economy(minerals=10_000, used_supply=BASE_SUPPLY)
    assert not eco.can_afford("worker")
    eco.depots = 1
    assert eco.can_afford("worker")


def test_production_spawns_unit():
    world = World(cols=32, rows=32)
    world.economy[0].minerals = 50
    assert world.train(0, "worker")
    for _ in range(12 * 24):
        world.update(1 / 24)
    assert len(world.units) == 1

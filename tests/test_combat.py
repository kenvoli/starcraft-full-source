from starcraft.core.world import World


def test_units_fight_until_one_dies():
    world = World(cols=32, rows=32)
    a = world.add("tank", 5, 5, owner=0)
    b = world.add("soldier", 8, 5, owner=1)
    for _ in range(24 * 30):
        world.update(1 / 24)
    assert b.hp <= 0 and b not in world.units
    assert a.hp > 0


def test_fog_reveals_around_own_units():
    world = World(cols=32, rows=32)
    world.add("worker", 10, 10, owner=0)
    world.update(1 / 24)
    assert world.fog.visible[10, 10]
    assert not world.fog.visible[30, 30]
    assert world.fog.explored[10, 10]

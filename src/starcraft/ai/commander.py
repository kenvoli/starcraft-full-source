class Commander:
    """Simple build-order driven computer opponent."""

    BUILD_ORDER = ["worker", "worker", "soldier", "worker", "soldier", "ranger", "medic", "tank"]
    THINK_EVERY = 12  # frames between decisions (0.5s at 24 ticks)

    def __init__(self, owner: int) -> None:
        self.owner = owner
        self.step = 0

    def think(self, world) -> None:
        if world.frame % self.THINK_EVERY:
            return
        if self.step >= len(self.BUILD_ORDER):
            self.step = 2  # loop the army portion of the order
        if world.train(self.owner, self.BUILD_ORDER[self.step]):
            self.step += 1

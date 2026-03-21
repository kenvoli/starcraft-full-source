class Scene:
    """A screen of the game (loading, title, match ...)."""

    def __init__(self, game) -> None:
        self.game = game

    def handle_event(self, event) -> None:
        pass

    def update(self, dt: float) -> None:
        pass

    def draw(self, screen) -> None:
        pass

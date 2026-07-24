class LockstepSession:
    """Deterministic lockstep networking: only player commands are exchanged."""

    def __init__(self, players: int, latency_frames: int = 2) -> None:
        self.players = players
        self.latency = latency_frames
        self.pending = {}

    def submit(self, frame: int, player: int, command) -> None:
        self.pending.setdefault(frame + self.latency, {})[player] = command

    def ready(self, frame: int) -> bool:
        return len(self.pending.get(frame, {})) == self.players

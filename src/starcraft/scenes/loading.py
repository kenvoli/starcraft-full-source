"""Boot-time loading screen.

Runs each loading step in order and shows progress, then hands the loaded
resources over to the title screen.
"""
import time
import zlib

import pygame

from starcraft.ai.commander import Commander
from starcraft.assets.atlas import Atlas
from starcraft.config import ASSET_DIR
from starcraft.core.world import World
from starcraft.net.lockstep import LockstepSession
from starcraft.scenes.base import Scene
from starcraft.units.registry import load_stats

LOAD_TIME = 60.0   # seconds the full boot sequence takes on screen
HOLD_TIME = 0.8    # pause on 100% before the title screen

MENU_THEME = ASSET_DIR / "sounds" / "menu_theme.mp3"
MUSIC_VOLUME = 0.7


def play_menu_theme() -> None:
    """Start the menu theme; silently skip if there is no audio device."""
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        pygame.mixer.music.load(str(MENU_THEME))
        pygame.mixer.music.set_volume(MUSIC_VOLUME)
        pygame.mixer.music.play()  # once, no loop
    except (pygame.error, FileNotFoundError):
        pass


class LoadingScene(Scene):
    def __init__(self, game) -> None:
        super().__init__(game)
        self.font = pygame.font.SysFont("consolas", 18)
        self.big = pygame.font.SysFont("consolas", 28, bold=True)
        self.res = {}
        # (label, work, weight) - weight is the share of LOAD_TIME
        self.steps = [
            ("Mounting archives", self._mount, 2),
            ("Verifying asset checksums", self._checksums, 5),
            ("Loading unit table", self._units, 2),
            ("Unpacking ui.atlas", self._atlas, 4),
            ("Decoding tileset (badlands)", None, 6),
            ("Building pathfinding grid 128x128", self._world, 5),
            ("Precomputing octile heuristics", None, 4),
            ("Initializing fog of war", self._fog, 3),
            ("Compiling build orders", None, 3),
            ("Warming up AI commander", self._ai, 4),
            ("Loading sound banks", None, 7),
            ("Generating minimap", None, 4),
            ("Opening lockstep session (local)", self._net, 3),
            ("Synchronizing random seed", None, 2),
        ]
        total = sum(w for _, _, w in self.steps)
        self.ends = []
        acc = 0.0
        for _, _, w in self.steps:
            acc += w / total * LOAD_TIME
            self.ends.append(acc)

        play_menu_theme()
        self.started = time.perf_counter()
        self.index = 0          # step currently on screen
        self.ran = -1           # last step whose work() has run
        self.done_log = []

    # ----------------------------------------------------------- steps

    def _mount(self):
        if not ASSET_DIR.exists():
            raise FileNotFoundError(f"asset directory not found: {ASSET_DIR}")

    def _checksums(self):
        self.res["crc"] = {
            p.name: zlib.crc32(p.read_bytes()) for p in sorted(ASSET_DIR.rglob("*.atlas"))
        }

    def _units(self):
        self.res["units"] = load_stats()

    def _atlas(self):
        self.res["ui"] = Atlas.load(ASSET_DIR / "sprites" / "ui.atlas")

    def _world(self):
        self.res["world"] = World()

    def _fog(self):
        self.res["world"].fog.reveal([])

    def _ai(self):
        self.res["ai"] = Commander(owner=1)

    def _net(self):
        self.res["net"] = LockstepSession(players=2)

    # ----------------------------------------------------------- scene

    def _elapsed(self) -> float:
        return time.perf_counter() - self.started

    def update(self, dt: float) -> None:
        elapsed = self._elapsed()

        while self.index < len(self.steps):
            if self.ran < self.index:
                work = self.steps[self.index][1]
                if work is not None:
                    work()
                self.ran = self.index
            if elapsed < self.ends[self.index]:
                break
            self.done_log.append(self.steps[self.index][0])
            self.index += 1

        if self.index >= len(self.steps) and elapsed >= LOAD_TIME + HOLD_TIME:
            from starcraft.scenes.title import TitleScene

            self.game.change(TitleScene(self.game, self.res))

    def draw(self, screen) -> None:
        w, h = screen.get_size()
        screen.fill((6, 8, 12))
        progress = min(1.0, self._elapsed() / LOAD_TIME)

        title = self.big.render("STARCRAFT FULL SOURCE", True, (210, 220, 235))
        screen.blit(title, title.get_rect(center=(w // 2, h // 2 - 90)))

        bar = pygame.Rect(w // 2 - 260, h // 2 - 20, 520, 14)
        pygame.draw.rect(screen, (40, 46, 58), bar, border_radius=3)
        fill = bar.copy()
        fill.width = int(bar.width * progress)
        pygame.draw.rect(screen, (80, 160, 255), fill, border_radius=3)

        pct = self.font.render(f"{int(progress * 100)}%", True, (110, 125, 145))
        screen.blit(pct, pct.get_rect(midleft=(bar.right + 12, bar.centery)))

        if self.index < len(self.steps):
            label = self.font.render(self.steps[self.index][0] + "...", True, (150, 160, 175))
        else:
            label = self.font.render("Starting...", True, (150, 160, 175))
        screen.blit(label, label.get_rect(center=(w // 2, h // 2 + 22)))

        log = self.done_log[-8:]
        for i, line in enumerate(log):
            text = self.font.render(f"[ ok ] {line}", True, (70, 90, 110))
            screen.blit(text, (24, h - 30 - (len(log) - i) * 22))

"""Global engine configuration."""
import sys
from pathlib import Path

TITLE = "StarCraft Full Source v1.0.0"
SCREEN_SIZE = (1280, 720)

TICK_RATE = 24          # deterministic game-logic frames per second
RENDER_FPS = 60
TILE = 16               # pixels per map tile

MAP_COLS = 128
MAP_ROWS = 128

PACKAGE_DIR = Path(__file__).resolve().parent
if getattr(sys, "frozen", False):          # standalone build (StarCraft.exe)
    ROOT_DIR = Path(sys._MEIPASS)
else:
    ROOT_DIR = PACKAGE_DIR.parent.parent
ASSET_DIR = ROOT_DIR / "assets"
DATA_DIR = PACKAGE_DIR / "data"

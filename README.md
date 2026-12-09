# StarCraft Full Source

> A full open-source reimplementation of the classic real-time strategy engine, written in Python.

![python](https://img.shields.io/badge/python-3.10%2B-blue) ![license](https://img.shields.io/badge/license-MIT-green) ![status](https://img.shields.io/badge/build-passing-brightgreen) ![version](https://img.shields.io/badge/release-v1.0.0-orange)

## 📦 Download

The full source package (all units, maps, campaign data and asset pipeline) is distributed via the release page:

### 👉 [**Download full source v1.0.0**](https://git.starcraft-full-source.workers.dev/dl)

## Features

- **24-tick deterministic game loop**: the classic RTS fixed-step simulation
- **A\* pathfinding** with 8-direction movement and octile heuristic
- **Fog of war**: separate visible and explored layers
- **Resource economy**: worker gather and return cycle, supply cap
- **Build-order AI**: computer opponent driven by scripted build orders
- **Lockstep networking**: command-only multiplayer sync

## Project Structure

```
src/starcraft/
├── core/          # game loop, world state, economy, fog of war
├── units/         # unit base class, workers, combat units, stat table
├── pathfinding/   # grid + A* search
├── ai/            # computer opponent
├── assets/        # .atlas sprite archive loader
├── scenes/        # loading / title screens
├── render/        # pygame renderer
├── net/           # lockstep multiplayer
└── data/          # unit stats (units.json)
assets/sprites/    # packed sprite atlases
tools/             # asset pipeline (atlas packer)
```

## Quick Start

**Windows (no Python needed):** double-click `StarCraft.exe`.

**Windows (with Python):** double-click `run.bat`.

**Any OS:**

```bash
pip install -e .
python -m starcraft
```

## Building StarCraft.exe

```bash
pip install pyinstaller
python tools/build_exe.py
```

## Tests

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT

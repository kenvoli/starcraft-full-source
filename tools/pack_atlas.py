"""Pack sprite sheets into a .atlas archive.

Usage:
    python tools/pack_atlas.py assets/sprites/units.atlas sheet0.png sheet1.png ...

Page names are taken from the file names (without extension).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from starcraft.assets.atlas import Atlas, Page  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 1
    out, *sheets = argv[1:]
    pages = [Page(Path(s).stem, Path(s).read_bytes()) for s in sheets]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_bytes(Atlas.pack(pages))
    print(f"packed {len(pages)} page(s) -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

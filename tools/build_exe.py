"""Build a standalone Windows executable (no Python needed to run it).

Usage:
    pip install pyinstaller
    python tools/build_exe.py

Output: StarCraft.exe in the repository root.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEP = ";" if sys.platform == "win32" else ":"


def main() -> int:
    build = ROOT / "build"
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm", "--clean", "--onefile", "--windowed",
        "--name", "StarCraft",
        "--paths", str(ROOT / "src"),
        "--add-data", f"{ROOT / 'assets'}{SEP}assets",
        "--add-data", f"{ROOT / 'src' / 'starcraft' / 'data'}{SEP}starcraft/data",
        "--distpath", str(build / "dist"),
        "--workpath", str(build / "work"),
        "--specpath", str(build),
        str(ROOT / "src" / "starcraft" / "__main__.py"),
    ]
    subprocess.run(cmd, check=True)
    shutil.copy2(build / "dist" / "StarCraft.exe", ROOT / "StarCraft.exe")
    print(f"built {ROOT / 'StarCraft.exe'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

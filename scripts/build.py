"""Run native checks and compile the Blood C ABI library."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
ext = {"win32": ".dll", "darwin": ".dylib"}.get(sys.platform, ".so")


def blood(*args):
    subprocess.run(["blood", *args], cwd=root / "native", check=True)


for verb in ("check", "lint", "test"):
    blood(verb)
blood("build", "windowjoin", "--emit", "cdylib", "--emit-header", "../windowjoin.h",
      "-o", "../windowjoin/_windowjoin" + ext)

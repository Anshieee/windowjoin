"""Collect verified CI packages and standalone archives for the current tag."""
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import sys
import tarfile
import zipfile

root = Path(__file__).resolve().parents[1]
version = re.search(r'^version = "([^"]+)"', (root / "pyproject.toml").read_text(), re.M)[1]
base = "windowjoin-" + version
source, target = map(Path, sys.argv[1:])
target.mkdir(parents=True, exist_ok=False)

for suffix, os_name, native in (("linux_x86_64", "Linux", ".so"), ("win_amd64", "Windows", ".dll")):
    wheel = source / ("package-" + os_name) / f"{base}-py3-none-{suffix}.whl"
    with zipfile.ZipFile(wheel) as files:
        assert files.testzip() is None
        assert any(name.endswith("windowjoin/_windowjoin" + native) for name in files.namelist())
    shutil.copyfile(wheel, target / wheel.name)

sdist = source / "package-Linux" / f"{base}.tar.gz"
with tarfile.open(sdist) as files:
    names = files.getnames()
    for name in ["native/package.blood", "native/lib.blood", "native/abi.blood", "native/index.blood",
                 "native/packed.blood", "native/schedule.blood", "native/rounds.blood",
                 "native/stream.blood", "native/lib_tests.blood", "scripts/build.py",
                 "windowjoin/__init__.py"]:
        assert f"{base}/{name}" in names
shutil.copyfile(sdist, target / sdist.name)

with zipfile.ZipFile(target / f"{base}-blood.zip", "w", zipfile.ZIP_DEFLATED) as files:
    for path in sorted((root / "native").glob("*.blood")):
        files.write(path, "windowjoin/" + path.name)
    for name in ("LICENSE", "windowjoin.h", "docs/API.md"):
        files.write(root / name, name)

with zipfile.ZipFile(target / f"{base}-site.zip", "w", zipfile.ZIP_DEFLATED) as files:
    for name in ("index.html", "github-stars.js", "style.css", "main.mjs", "kernel.mjs", "sculpture.mjs",
                 "windowjoin.wasm", "logo.svg", "results.json"):
        files.write(root / "site" / name, name)
    config = json.loads((root / "vercel.json").read_text())
    del config["outputDirectory"]
    files.writestr("vercel.json", json.dumps(config, indent=2) + "\n")

manifest = "".join(f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in sorted(target.iterdir()))
(target / "SHA256SUMS.txt").write_text(manifest, encoding="ascii", newline="\n")
print(manifest)

"""Produce a platform-specific wheel with a Python-independent C ABI."""
from pathlib import Path
import subprocess
import sys

from setuptools import setup
from setuptools.command.bdist_wheel import bdist_wheel
from setuptools.command.build_py import build_py


class Build(build_py):
    def run(self):
        subprocess.run([sys.executable, "scripts/build.py"], check=True)
        super().run()
        ext = {"win32": ".dll", "darwin": ".dylib"}.get(sys.platform, ".so")
        self.copy_file("windowjoin/_windowjoin" + ext, str(Path(self.build_lib) / "windowjoin"))


class Wheel(bdist_wheel):
    def finalize_options(self):
        super().finalize_options()
        self.root_is_pure = False

    def get_tag(self):
        return "py3", "none", super().get_tag()[2]


setup(cmdclass={"bdist_wheel": Wheel, "build_py": Build})

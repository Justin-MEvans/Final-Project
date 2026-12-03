import argparse
import hashlib
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parent
HADOLINT_VERSION = "v2.14.0"
HADOLINT_ASSETS = {
    "Windows": ("hadolint-windows-x86_64.exe", "8e0ee174f88edb14f207a68430c7a53c2883ed509cdbde9a3a26fffa140fa5e4"),
    "Linux": ("hadolint-linux-x86_64", "6bf226944684f56c84dd014e8b979d27425c0148f61b3bd99bcc6f39e9dc5a47"),
}
TEST_PACKAGES = {"pandas", "PyYAML", "pypdf"}


def install_hadolint():
    system = platform.system()
    architecture = platform.machine().lower()
    if architecture not in ("amd64", "x86_64"):
        raise RuntimeError("Automatic Hadolint setup supports x86_64 only; install it manually.")
    if system not in HADOLINT_ASSETS:
        raise RuntimeError(f"Install Hadolint manually for {system} and add it to PATH.")
    asset, expected = HADOLINT_ASSETS[system]
    base = f"https://github.com/hadolint/hadolint/releases/download/{HADOLINT_VERSION}/"
    directory = ROOT / "tools"
    directory.mkdir(exist_ok=True)
    binary = directory / ("hadolint.exe" if system == "Windows" else "hadolint")
    with urllib.request.urlopen(base + asset, timeout=60) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("Hadolint checksum mismatch.")
    binary.write_bytes(data)
    binary.chmod(binary.stat().st_mode | 0o111)
    subprocess.run([str(binary), "--version"], check=True)
    return binary


def build_binary():
    data = [ROOT / "main.py", *sorted((ROOT / "ece").glob("*.py"))]
    name = "ece" if os.name == "nt" else "ece-cli"
    command = [sys.executable, "-m", "PyInstaller", "--onefile", "--noconfirm", "--name", name,
               "--exclude-module", "ece", "--distpath", str(ROOT)]
    with tempfile.TemporaryDirectory(prefix="ece-build-") as work:
        command.extend(["--workpath", work, "--specpath", work])
        for path in data:
            directory = Path("source") / path.parent.relative_to(ROOT)
            command.extend(["--add-data", f"{path}:{directory.as_posix()}"])
        subprocess.run([*command, str(ROOT / "main.py")], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--hadolint", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--test-only", action="store_true", help="Install only test dependencies and run tests")
    mode.add_argument("--pull", action="store_true", help="Pull and run tests locally")
    mode.add_argument("--build", action="store_true", help="Build the PyInstaller executable")
    args = parser.parse_args()
    dependencies = ROOT / "requirements.txt"
    if args.build:
        build_binary()
        return
    if args.pull:
        subprocess.run(["git", "pull"], cwd=ROOT, check=True)
    else:
        if args.test_only:
            packages = [line for line in dependencies.read_text().splitlines()
                        if line.split("==", 1)[0] in TEST_PACKAGES]
        else:
            packages = ["-r", str(dependencies)]
        subprocess.run([sys.executable, "-m", "pip", "install", *packages], check=True)
    if args.hadolint:
        install_hadolint()
    environment = os.environ.copy()
    environment["PATH"] = str(ROOT / "tools") + os.pathsep + environment["PATH"]
    if args.hadolint and not shutil.which("hadolint", path=environment["PATH"]):
        raise RuntimeError("Hadolint is missing after setup.")
    subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
                   cwd=ROOT, env=environment, check=True)


if __name__ == "__main__":
    main()
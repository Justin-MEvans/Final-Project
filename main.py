import sys


def run_in_venv():
    import os
    from pathlib import Path
    import subprocess

    arguments = sys.argv[1:]
    windows = os.name == "nt"
    python_path = Path("Scripts/python.exe" if windows else "bin/python")
    active = os.environ.get("VIRTUAL_ENV")
    if arguments[:1] == ["--python"]:
        if len(arguments) < 2:
            print("Provide the path to the virtual environment's Python after --python.", file=sys.stderr)
            return 2
        python = Path(os.path.abspath(arguments[1]))
        arguments = arguments[2:]
    else:
        base = Path(active) if active else Path(sys.executable).parent / ".venv"
        python = base / python_path
    if not python.is_file() or not (python.parent.parent / "pyvenv.cfg").is_file():
        print("Activate a Python virtual environment or pass --python with its interpreter.", file=sys.stderr)
        return 2
    if windows:
        from ctypes import windll

        windll.kernel32.SetDllDirectoryW(None)
    else:
        original = os.environ.pop("LD_LIBRARY_PATH_ORIG", None)
        os.environ.pop("LD_LIBRARY_PATH", None)
        if original is not None:
            os.environ["LD_LIBRARY_PATH"] = original
    entry = Path(sys._MEIPASS) / "source" / "main.py"
    os.environ["ECE_ROOT"] = str(Path(sys.executable).resolve().parent)
    try:
        return subprocess.call([str(python), "-B", str(entry), *arguments])
    except OSError as error:
        print(f"Cannot start virtual environment Python: {error}", file=sys.stderr)
        return 2


if getattr(sys, "frozen", False):
    raise SystemExit(run_in_venv())


import argparse
import csv
import os
from pathlib import Path

from ece.cli import main as compare_pair
from ece.extractor import GemmaGenerator, extract_pdf_kdes, validate_documents
from ece.comparator import load_yaml_files, compare_names, compare_requirements
from ece.executor import (
    NO_DIFFERENCES, NO_MAPPING, execute_hadolint, load_difference_files, map_rules, write_csv,
)
ROOT = Path(os.environ.get("ECE_ROOT", Path(__file__).resolve().parent))


def run_project(argv):
    output = ROOT / "results"
    parser = argparse.ArgumentParser(
        prog="main.py project-run",
        description="Generate the three YAML files and compare the five assignment pairs.",
    )
    parser.add_argument("dockerfiles", nargs="?")
    parser.add_argument("--scan-only", action="store_true", help="Reuse the finalized submission YAML")
    parser.add_argument("--fast-scan", action="store_true", help="Pass up to 50 files per Hadolint invocation")
    parser.add_argument("--hadolint", default=str(ROOT / "tools" / ("hadolint.exe" if os.name == "nt" else "hadolint")))
    args = parser.parse_args(argv)
    if args.scan_only and not args.dockerfiles:
        parser.error("--scan-only requires the Dockerfile dataset path")

    if args.scan_only:
        staged = ROOT / "final-submission" / "results" / "task-1"
        if not staged.is_dir():
            staged = output / "task-1"
        paths = [staged / f"v{version}" / f"docker-cis-v{version}-1-kdes.yaml" for version in range(3)]
        for path in paths:
            load_yaml_files(path, path)
    else:
        local_model = ROOT / "models" / "gemma-3-1b-it"
        generator = GemmaGenerator(model_path=str(local_model) if local_model.is_dir() else None)
        paths = []
        for version in range(3):
            source = ROOT / f"docker-cis-v{version}.pdf"
            document = validate_documents(source, source)[0]
            directory = output / "task-1" / f"v{version}"
            paths.extend(extract_pdf_kdes((document,), directory, generator))
    scans = {}
    for a, b in ((0, 1), (0, 2), (1, 2), (1, 1), (2, 2)):
        pair = f"compare-v{a}-v{b}"
        directory = output / "task-2" / pair
        left, right = load_yaml_files(paths[a], paths[b])
        names = compare_names(left, right, directory / "element-differences.txt")
        requirements = compare_requirements(left, right, directory / "requirement-differences.txt")
        if args.dockerfiles:
            directory = output / "task-3" / pair
            rules = map_rules(load_difference_files(names, requirements), directory / "rules.txt")
            key = rules.read_text(encoding="utf-8").strip()
            if key in (NO_DIFFERENCES, NO_MAPPING):
                key = None
            if key not in scans:
                print(f"Scanning dataset for v{a}/v{b}", flush=True)
                failures = []
                frame = execute_hadolint(
                    rules, args.dockerfiles, args.hadolint,
                    failures=failures, batch_size=50 if args.fast_scan else 1,
                    progress=lambda done, total: print(f"  {done:,}/{total:,} checked ({len(failures):,} failed)", flush=True),
                )
                scans[key] = frame, failures
            frame, failures = scans[key]
            write_csv(frame, directory / "scan-results.csv")
            with (directory / "scan-errors.csv").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["FilePath", "Error"])
                writer.writerows(failures)
    print("Finished.", flush=True)
    return 0


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if args and args[0] == "project-run":
        return run_project(args[1:])
    return compare_pair(args)


if __name__ == "__main__":
    raise SystemExit(main())
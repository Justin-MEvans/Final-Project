import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys

from .comparator import load_yaml_files, compare_names, compare_requirements
from .executor import load_difference_files, map_rules, execute_hadolint, write_csv
from .extractor import MODEL_ID, GemmaGenerator, extract_pdf_kdes, validate_documents


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare CIS PDFs and scan Dockerfiles with Hadolint.")
    parser.add_argument("first", type=Path, help="First PDF (or YAML with --from-yaml)")
    parser.add_argument("second", type=Path, help="Second PDF (or YAML with --from-yaml)")
    parser.add_argument("dockerfiles", type=Path, help="Dockerfile, dataset directory, or ZIP")
    parser.add_argument("--output", type=Path, default=Path("results/pair"),
                        help="Fresh output directory (default: results/pair)")
    root = Path(os.environ.get("ECE_ROOT", Path(__file__).resolve().parents[1]))
    installed_hadolint = root / "tools" / ("hadolint.exe" if os.name == "nt" else "hadolint")
    parser.add_argument("--hadolint", default=str(installed_hadolint) if installed_hadolint.is_file() else "hadolint")
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    parser.add_argument("--model-path", help="Local copy of google/gemma-3-1b-it")
    parser.add_argument("--max-files", type=int, help="Scan only this many Dockerfiles (sample, not full results)")
    parser.add_argument("--fast-scan", action="store_true", help="Pass up to 50 files per Hadolint invocation")
    parser.add_argument("--from-yaml", action="store_true", help="Run Tasks 2 and 3 using existing KDE YAML")
    args = parser.parse_args(argv)
    try:
        if args.max_files is not None and args.max_files < 1:
            raise ValueError("--max-files must be positive.")
        if not args.dockerfiles.exists():
            raise ValueError(f"Dockerfile dataset not found: {args.dockerfiles}")
        if not shutil.which(args.hadolint):
            raise FileNotFoundError("Hadolint is missing; install it or pass --hadolint with its path.")
        if args.output.exists() and any(args.output.iterdir()):
            raise ValueError("Output directory is not empty; choose a new --output directory.")
        args.output.mkdir(parents=True, exist_ok=True)
        if args.from_yaml:
            yaml_paths = (args.first, args.second)
        else:
            documents = validate_documents(args.first, args.second)
            generator = GemmaGenerator(args.device, args.model_path)
            yaml_paths = extract_pdf_kdes(documents, args.output, generator)
        left, right = load_yaml_files(*yaml_paths)
        names = compare_names(left, right, args.output / "element-differences.txt")
        requirements = compare_requirements(left, right, args.output / "requirement-differences.txt")
        rules = map_rules(load_difference_files(names, requirements), args.output / "rules.txt")
        failures = []
        frame = execute_hadolint(rules, args.dockerfiles, args.hadolint, args.max_files,
                                 batch_size=50 if args.fast_scan else 1, failures=failures)
        write_csv(frame, args.output / "scan-results.csv")
        for path, error in failures:
            print(f"Hadolint could not scan {path}: {error}", file=sys.stderr)
        manifest = {
            "model": MODEL_ID if not args.from_yaml else None,
            "mode": "existing-yaml" if args.from_yaml else "gemma",
            "scan_scope": "sample" if args.max_files is not None else "full",
            "max_files": args.max_files,
            "completed_utc": datetime.now(timezone.utc).isoformat(),
            "inputs": [{"name": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                       for p in (args.first, args.second)],
            "findings": int(frame["COUNT"].sum()) if not frame.empty else 0,
            "scan_failures": len(failures),
        }
        (args.output / "run.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(f"Results: {args.output.resolve()}")
        return 0
    except (OSError, ValueError, RuntimeError, ImportError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
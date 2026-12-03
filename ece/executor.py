import csv
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

import pandas as pd
import yaml
from .comparator import NO_NAMES, NO_REQUIREMENTS

COLUMNS = ["FilePath", "DefaultSeverity", "RULEID", "COUNT"]
NO_DIFFERENCES = "NO DIFFERENCES FOUND"
NO_MAPPING = "NO MAPPING FOUND"
MAPPINGS = (
    (r"(container user|user for the container|non-root user|non root user)", ("DL3002",)),
    (r"(healthcheck|health check).*(image|instruction)|image.*(healthcheck|health check)",
     ("DL3057", "DL3012")),
    (r"copy.*instead of.*add|copy.*rather than.*add|use.*copy.*not.*add", ("DL3020",)),
    (r"(image|base image).*(pin|explicit.*tag|version tag)|pin.*image", ("DL3006", "DL3007")),
    (r"(unnecessary|additional).*packages|packages.*(unnecessary|additional)", ("DL3015",)),
)


def load_difference_files(names_file, requirements_file):
    names = Path(names_file).read_text(encoding="utf-8").strip()
    requirements = Path(requirements_file).read_text(encoding="utf-8").strip()
    if not names or not requirements:
        raise ValueError("Difference files must not be empty.")
    if names != NO_NAMES and any(line == NO_NAMES for line in names.splitlines()):
        raise ValueError("Mixed name sentinel and differences.")
    if requirements != NO_REQUIREMENTS:
        rows = list(csv.reader(io.StringIO(requirements)))
        if any(len(row) != 2 or not all(part.strip() for part in row) for row in rows):
            raise ValueError("Requirement differences must contain NAME,REQU pairs.")
    return names, requirements


def map_rules(differences, destination):
    names, requirements = differences
    if names == NO_NAMES and requirements == NO_REQUIREMENTS:
        result = NO_DIFFERENCES
    else:
        texts = [row[1] for row in csv.reader(io.StringIO(requirements))] \
            if requirements != NO_REQUIREMENTS else names.splitlines()
        selected = set()
        for text in texts:
            for pattern, rules in MAPPINGS:
                if re.search(pattern, text, re.IGNORECASE):
                    selected.update(rules)
        result = "\n".join(sorted(selected)) or NO_MAPPING
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(result + "\n", encoding="utf-8")
    return path


def _is_dockerfile(path):
    name = path.name.lower()
    return ("__MACOSX" not in path.parts and not name.startswith("._") and
            (name == "dockerfile" or name.startswith("dockerfile.") or
             name.endswith(".dockerfile")))


def _dockerfiles(source, temporary, max_files=None):
    source = Path(source).resolve()
    if source.is_file() and source.suffix.lower() == ".zip":
        with zipfile.ZipFile(source) as archive:
            entries = archive.infolist()
            if len(entries) > 2000000 or sum(e.file_size for e in entries) > 10 * 1024**3:
                raise ValueError("ZIP is too large to extract safely.")
            root = Path(temporary).resolve()
            for entry in entries:
                target = (root / entry.filename).resolve()
                if not target.is_relative_to(root) or "\\" in entry.filename:
                    raise ValueError("Unsafe ZIP path.")
                if (entry.external_attr >> 16) & 0o170000 == 0o120000:
                    raise ValueError("ZIP symlinks are not supported.")
            candidates = sorted((e for e in entries if not e.is_dir() and
                                 _is_dockerfile(Path(e.filename))), key=lambda e: e.filename)
            if max_files is not None:
                candidates = candidates[:max_files]
            for entry in candidates:
                archive.extract(entry, root)
        source = root
    if source.is_dir():
        files = sorted(p for p in source.rglob("*") if p.is_file() and _is_dockerfile(p))
        if max_files is not None:
            files = files[:max_files]
        root = source
    elif source.is_file():
        files, root = [source], source.parent
    else:
        raise ValueError(f"Dockerfile input does not exist: {source}")
    if not files:
        raise ValueError("No Dockerfiles found; expected Dockerfile, Dockerfile.*, or *.dockerfile.")
    return root, files


def _scan(binary, dockerfile, config):
    environment = {k: v for k, v in os.environ.items() if not k.startswith("HADOLINT_")}
    paths = dockerfile if isinstance(dockerfile, list) else [dockerfile]
    process = subprocess.run(
        [binary, "--config", str(config), "--format", "json",
         "--no-fail", "--disable-ignore-pragma", *map(str, paths)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        timeout=120, env=environment,
    )
    if process.returncode != 0:
        raise RuntimeError(f"Hadolint failed for {dockerfile}: {process.stderr.strip()}")
    try:
        data = json.loads(process.stdout)
        if not isinstance(data, list) or any(
            not isinstance(row, dict) or not {"code", "level", "message"} <= row.keys()
            for row in data
        ):
            raise ValueError("Invalid Hadolint JSON schema.")
    except (ValueError, TypeError) as error:
        raise RuntimeError(f"Invalid Hadolint output for {dockerfile}") from error
    return data


def _scan_batch(binary, files, config, selected, root, failures):
    if len(files) == 1:
        target = files[0]
    else:
        target = files
    try:
        config.write_text("{}\n", encoding="utf-8")
        findings = _scan(binary, target, config)
        if selected is not None:
            ignored = sorted({finding["code"] for finding in findings} - selected)
            if ignored:
                config.write_text(yaml.safe_dump({"ignored": ignored}), encoding="utf-8")
                findings = _scan(binary, target, config)
            findings = [item for item in findings if item["code"] in selected]
        names = {str(path).replace("\\", "/"): path.relative_to(root).as_posix() for path in files}
        rows = []
        for finding in findings:
            if len(files) == 1:
                name = files[0].relative_to(root).as_posix()
            else:
                name = names.get(str(finding.get("file", "")).replace("\\", "/"))
                if name is None:
                    raise RuntimeError("Hadolint did not identify the source file in batch output.")
            rows.append({"FilePath": name, "DefaultSeverity": finding["level"], "RULEID": finding["code"]})
        return rows
    except (RuntimeError, subprocess.TimeoutExpired) as error:
        if len(files) > 1:
            middle = len(files) // 2
            return (_scan_batch(binary, files[:middle], config, selected, root, failures)
                    + _scan_batch(binary, files[middle:], config, selected, root, failures))
        if failures is None:
            raise
        failures.append((files[0].relative_to(root).as_posix(), str(error)))
        return []


def execute_hadolint(rules_file, dockerfiles, executable="hadolint", max_files=None, *, failures=None, progress=None, batch_size=1):
    if max_files is not None and max_files < 1:
        raise ValueError("max_files must be positive.")
    text = Path(rules_file).read_text(encoding="utf-8").strip()
    selected = None if text in (NO_DIFFERENCES, NO_MAPPING) else set(text.splitlines())
    if selected is not None and (not selected or any(
            not re.fullmatch(r"(DL|SC)\d{4}", code) for code in selected)):
        raise ValueError("Rules file must contain rule IDs or a supported sentinel.")
    binary = shutil.which(str(executable))
    if not binary:
        raise FileNotFoundError(f"Hadolint not found: {executable}; run python install.py --hadolint.")
    rows = []
    with tempfile.TemporaryDirectory(prefix="ece-") as directory:
        root, files = _dockerfiles(dockerfiles, Path(directory) / "dataset", max_files)
        config = Path(directory) / "hadolint.yaml"
        config.write_text("{}\n", encoding="utf-8")
        for start in range(0, len(files), batch_size):
            batch = files[start:start + batch_size]
            rows.extend(_scan_batch(binary, batch, config, selected, root, failures))
            done = start + len(batch)
            if progress is not None and (done // 1000 > start // 1000 or done == len(files)):
                progress(done, len(files))
    if failures and len(failures) == len(files):
        raise RuntimeError(f"Hadolint failed on every input. First error: {failures[0][1]}")
    frame = pd.DataFrame(rows, columns=COLUMNS[:3])
    if frame.empty:
        return pd.DataFrame(columns=COLUMNS)
    return frame.groupby(COLUMNS[:3], dropna=False).size().reset_index(name="COUNT")[COLUMNS]


def write_csv(frame, destination):
    if list(frame.columns) != COLUMNS:
        raise ValueError(f"Expected DataFrame columns: {COLUMNS}")
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
    return path